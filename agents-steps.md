# Agents — step-by-step sequence

What happens, in order, from the moment a contract is dropped in until a client-ready
report comes out. Three agents run back to back: **detection** finds and ranks,
**exploitation** proves, **report** writes it up. Ethereal is used as the running example.

```
 contract ─▶ ┌──────── DETECTION ───────┐ ─▶ candidates.json ─▶ ┌─── EXPLOITATION ───┐ ─▶ results + PoC ─▶ ┌──── REPORT ────┐ ─▶ client report
             │ map · slither · fuzz ·    │                       │ plan · build · run │                    │ classify ·      │
             │ fork · symbolic · RAG ·   │                       │ · iterate · confirm│                    │ severity · write│
             │ reason · rank             │                       └────────────────────┘                    └─────────────────┘
             └───────────────────────────┘
```

---

## Input

You place the contract at `targets/<name>/src/<file>.sol` (for Ethereal:
`targets/ethereal/src/ethereal.sol`) and start the detection-agent. **Strongly
recommended:** also drop a `targets/<name>/SPEC.md` (copy `templates/SPEC.md`) with the
team's own stated invariants, roles/trust assumptions and threat model — this is the
single biggest lever on find rate, because most criticals are protocol-specific
business-logic bugs that no pattern tool catches. Without it the agent *infers* the rules
from the code (weaker); with it the agent is handed the rules the protocol was *supposed*
to guarantee. (A sentence of intent in the prompt still helps if you have no SPEC.md.)

> **One-time prerequisite — the knowledge base.** `bash scripts/setup.sh` pulls the
> **DeFiHackLabs** submodule (~950 runnable PoCs of real on-chain exploits),
> regenerates the historical-finding corpus from it (`scripts/ingest_defihacklabs.py`
> → ~930 findings in `knowledge-base/findings/defihacklabs/`, each carrying the
> incident's root cause, loss, chain and the rekt / PeckShield / BlockSec / Medium
> post-mortem links), and builds the search index (`scripts/ingest.py`). This is the
> **data layer** the RAG step (Step 5) retrieves from. Adding more incidents never
> changes the agent — re-run the two ingest scripts and the agent sees them.

---

## AGENT 1 — detection-agent

Goal: turn a raw contract into a **ranked list of concrete, exploitable candidates**
(`candidates.json`). It does **not** write the final exploit.

### Step 0 — Spec intake (if `SPEC.md` is present)
Before touching the code, the agent reads `targets/<name>/SPEC.md` and lifts out:
- the team's **stated invariants** — tagged `provenance: stated` (high trust),
- **roles & trust assumptions** — who is privileged and assumed honest,
- the **threat model** — what must never happen, and to whom,
- **dependency assumptions** — e.g. "wstETH is 1:1, non-rebasing in our accounting".

It then reads the code **looking for spec-vs-code divergence**: anything the code does
that contradicts a stated invariant or assumption becomes a candidate on its own — this
is where most *business-logic* criticals hide. If there's no `SPEC.md`, the agent says so
and relies on inferred invariants only (Step 1).
> *Ethereal:* the SPEC states "ETH and wstETH backing pools never cross" and "`fees` is a
> single unit of account" — exactly the rules C1 violates. Handed those, the fuzzer is
> aimed straight at the bug instead of having to guess it.

### Step 1 — Map the contract & state the invariants
Reads the source and identifies:
- **Entry points** — which functions an outsider can call (e.g. `mint`, `redeem`).
- **Trust boundaries** — what's owner-only vs. open to any fresh wallet.
- **Value flows** — where ETH/tokens move in and out.
- **External calls** — oracles, tokens, other protocols.

Then it writes down the protocol's **core invariants** — the rules that must *always*
hold. Any invariant derived *here* (not from the spec) is tagged `provenance: inferred`
and carries less confidence than a `stated` one; the two lists are merged and deduped.
Bugs are invariant violations, so naming them first is what makes the rest work.
> *Ethereal:* "native ETH held ≥ ETH owed to outstanding ETH gems"; "the ETH and wstETH
> backing pools never cross"; "`fees` is a single unit of account."

### Step 2 — Static pass (Slither)
Runs `slither` as a lead generator. Keeps detectors that map to real loss (reentrancy,
arbitrary-send, unchecked calls, bad access control) and **discards the noise** (style,
naming). These are hints, not findings yet.
> *Ethereal:* Slither's reentrancy flags were kept as leads — then later discarded as
> false positives (see Step 3).

### Step 3 — Dynamic pass (fuzzing) — the strongest signal
For each invariant from Step 1, the agent **writes a property** and lets a fuzzer attack
it with millions of random call sequences:
- **Foundry invariant tests** — a handler that calls the entry points with fuzzed args
  from fuzzed actors, plus `invariant_*()` checks.
- **Echidna** — `echidna_*` boolean properties.
- Runs both via `bash scripts/fuzz.sh targets/<name>`.

Outcomes:
- A **broken** property = a near-proven bug. The fuzzer prints the failing call sequence
  → that becomes the candidate's `evidence` and `repro_harness` (half the exploit, free).
- A property that **survives** millions of runs is only *provisionally* clean — it must
  pass the coverage gate below before it counts as evidence of absence.
> *Ethereal:* the solvency invariant was **broken automatically** — counterexample
> `armWstFees → mintEth → withdrawFees` → 0.95 ETH < 1.0 ETH owed. The surviving
> reentrancy behavior confirmed Slither's flags were false positives.

### Step 3b — Coverage gate (did the fuzzer actually reach the code?)
A surviving invariant means **nothing** if the fuzzer never executed the function it
guards — a handler whose calls silently revert produces green runs over 0% coverage.
So `fuzz.sh` runs `scripts/coverage_gate.py`, which `forge coverage`s the harness, parses
the LCOV tracefile, and reports per-function reach (the `FNDA` hit-count: `FNDA:0` = never
executed) plus overall line/branch coverage for the target, then prints a **VERDICT**:
- **HIGH** (coverage ≥ threshold, relevant functions hit) → a surviving invariant is real
  evidence of absence. *Only now* may it down-rank a contradicting Slither lead.
- **LOW**, or any relevant entry point at `FNDA:0` → the fuzzer under-reached. The "pass"
  is **`inconclusive`, not clean**: keep the lead alive, fix the handler (silent reverts,
  too-tight args, missing `receive`/`onERC721Received`), re-run, and re-check the gate.
- **N/A** → a harness test failed (an invariant broke = a finding already), so there is
  nothing to gate.

The gate result is recorded in the `tooling.coverage` block and on each candidate, so a
reader can see exactly what was exercised. **The target is never called clean on survival
alone — only under a HIGH gate.**

### Step 3c — Fork-economic pass (DeFi targets, when an archive RPC is available)
Local fuzzing with mocks (Steps 3/3b) **cannot** find flash-loan + oracle attacks: there's
no real liquidity, no borrowable capital, no manipulable price. So for a protocol that
prices off an AMM/oracle or holds pooled value, the agent copies
`templates/ForkEconomic.t.sol` + `templates/ForkAddresses.sol` into `targets/<name>/test/`,
fills 4 TODOs (TARGET address, PROFIT_TOKEN, `_attackBody`, `obligations`), and runs it on
a **mainnet fork** — chain and RPC are selectable:
```
bash scripts/fuzz_fork.sh targets/<name> --chain ethereum --rpc $ETH_RPC_URL --block <n>
```
On the fork the fuzzer gets real attacker powers as fuzzable actions:
- **flash loan** — borrow up to 90% of a real pool (Balancer, fee-free) as capital,
- **swap-to-skew** — move a real AMM pool the target prices off of (oracle manipulation),
- **nextBlock** — a light ordering model for stale-price / multi-tx attacks.

And it asserts **economic invariants**: *no single-tx attacker profit* and *reserves ≥
obligations*. A break is a pre-evidenced flash-loan/oracle candidate (`needs_fork: true`)
— capture the sequence for the exploitation-agent.
> Needs an **archive** RPC (Alchemy/Ankr/QuickNode free tier); addresses resolve from the
> forked chain id automatically. **No RPC → the pass is "skipped (no RPC)", NOT clean** —
> logic fuzzing never searched the economic surface, so the agent must not claim it's safe.

### Step 4 — Symbolic pass (optional)
`bash scripts/symbolic.sh <file>` runs Halmos / Mythril *if installed* — exhaustive math
over input ranges, good for exact-value and overflow bugs fuzzing can't guess. Skips
cleanly if not installed; never blocks the pipeline.

### Step 5 — Retrieve (RAG)
For each surviving lead, queries the knowledge base
(`python3 scripts/search_kb.py "<bug shape>"`) to find similar **historical incidents**
and match the bug to a known class. The corpus is real: ~930 DeFiHackLabs incidents
(e.g. a reflection-burn drain, a bridge signature replay, a spot-price manipulation)
plus curated audit findings — each result comes back with its root cause, severity
class, loss, and a link to the **runnable PoC** + the original post-mortem. A strong
match does two things: it confirms the bug's *shape* ("this is the same
privileged-burn-then-`sync()` pattern as CashCowCoin"), and it hands the
exploitation-agent a worked precedent to copy from. Vector search if an embedding
backend is configured, else BM25 (always available, stdlib only).
> *Ethereal:* the cross-asset fee-unit confusion is an accounting-drift bug; RAG
> surfaced related fee/accounting incidents as shape precedents, but the decisive
> signal came from Step 3 (the fuzzer broke the solvency invariant on its own).

### Step 6 — Reason & rank
For every candidate, writes the **exact call sequence** a fresh unprivileged wallet uses
to break an invariant. If it can't write the steps, it's a hunch and gets dropped.
Candidates are ranked by (expected loss × confidence); anything the fuzzer/symbolic engine
already broke goes to the **top** as `preproven: true`.

### Step 7 — Emit `candidates.json`
Writes `targets/<name>/candidates.json`: the invariants, a `tooling` block (which passes
ran), and the ranked candidates (severity, confidence, mechanism, `attack_steps`,
`needs_fork`, `repro_harness`, `source_refs`). Leaves the fuzzing harnesses in
`targets/<name>/test/` for reuse.
> *Ethereal output:* 4 candidates; **C1 (High)** = shared `fees` mixes ETH & wstETH units
> → insolvency, at the top.

**→ Handoff:** `candidates.json` is the input to Agent 2.

---

## AGENT 2 — exploitation-agent

Goal: take **one** candidate and **prove it** with a runnable test that breaks the
contract from a fresh unprivileged wallet. A passing test is the proof. One run = one bug.

### Step 1 — Plan
Reads the chosen candidate. Restates the invariant it will break and the exact attack
sequence (reusing the fuzzer's counterexample if `repro_harness` is set). Decides the
environment:
- **`needs_fork = false`** → deploy a fresh local copy (+ mocks for external tokens).
- **`needs_fork = true`** → fork mainnet at a chosen block (real oracle/tokens/liquidity).
> *Ethereal C1:* pure accounting → local deploy + a 1:1 mock wstETH, no fork.

### Step 2 — Scaffold
Copies `templates/Exploit.t.sol` to `targets/<name>/test/<Cid>.t.sol`. Sets up fresh
`attacker`/`victim` wallets (never a privileged account), and funds them realistically
(`deal`, or a flash loan if the attack needs capital). If the candidate carries a RAG
match (Step 5), it opens that incident's **DeFiHackLabs PoC** under `lib/DeFiHackLabs/`
as a worked precedent — the flash-loan setup, fork block and attack structure are often
reusable almost verbatim.

### Step 3 — Write the attack + assert the invariant break
Encodes the `attack_steps`, then writes the assertion that measures a **real loss** —
attacker profit, or protocol insolvency. This assertion is the proof: it must be *false
on the broken contract and true on a fixed one*.
> *Ethereal C1:* assert `contract ETH balance < ETH owed`, and that the honest victim's
> `redeem()` reverts.

### Step 4 — Run
`forge test --match-path targets/<name>/test/<Cid>.t.sol -vvvv` (the `-vvvv` gives a full
execution trace on failure).

### Step 5 — Read the failure & iterate
Compile errors → fix interfaces. Reverts → read the trace: wrong block, missing approval,
too little funding, wrong call order, an unmet precondition. Fix **one thing at a time**
and re-run. The loop continues until:
- **Confirmed** — the invariant assertion passes (the attack worked), or
- **Give up** — after a bounded number of iterations, or once a precondition is proven
  impossible → reported as a valuable negative result (`refuted` / `inconclusive`).
> *Ethereal C1:* passed on the first iteration.

### Step 6 — Record the result
Writes `targets/<name>/results/<Cid>.json` (`status`, amounts, iterations, evidence) and
leaves the runnable PoC in place so anyone can re-verify with one command.
> *Ethereal C1:* `confirmed` — contract left with 0.9 ETH vs 1.0 ETH owed; victim redeem
> reverts. Re-run: `forge test --match-path targets/ethereal/test/C1.t.sol -vvvv`.

**→ Handoff:** the confirmed PoC + result feed **Agent 3**.

---

## AGENT 3 — report-agent

Goal: turn the confirmed results into the **client deliverable** — a professional report
in the style of top audit firms. It writes; it does not re-audit or invent findings.

### Step 1 — Gather & reconcile
Loads `candidates.json` + every `results/<Cid>.json` + the PoCs + `SPEC.md` + source.
A finding is **Confirmed** only if its result `status` is `confirmed` *and* a PoC exists;
`refuted` is dropped (or noted as investigated-not-exploitable); `inconclusive` / no-result
is reported honestly as **Unconfirmed** — never dressed up as proven.

### Step 2 — Classify severity
Assigns each finding **Impact × Likelihood** and reads severity off the matrix
(Critical/High/Medium/Low/Informational), weighted by the SPEC trust model — a bug a fresh
wallet triggers outranks one only a trusted role can. States the reasoning, not just the label.

### Step 3 — Establish scope
Pins the audited commit (`git rev-parse HEAD`), lists the files and the toolchain actually
run (from the `tooling` block), and records honest limits (LOW coverage, fork-economic
skipped, etc.) in Scope & Methodology.

### Step 4 — Write & verify
Writes the **technical report** `completed-audits/<YYYY-MM-DD>-<name>.md` (exec summary +
findings-at-a-glance, scope/methodology, detailed findings worst-first, remediation table,
reproduction appendix) and the plain-language **client summary**
`completed-audits/audit-<name>.md`. Re-runs each confirmed PoC to check it still passes
before handing off.
> *Ethereal:* C1 (High, ✅ Confirmed) with the passing PoC + measured 0.9 vs 1.0 ETH loss;
> C2–C4 as secondary findings; see `completed-audits/2026-11-27-ethereal.md`.

**→ Deliverable:** two files under `completed-audits/` — the engagement's output.

---

## The whole sequence at a glance

| # | Agent | Step | Produces |
|---|-------|------|----------|
| 0 | detection | **Spec intake** (`SPEC.md`) | stated invariants + threat model + spec-vs-code divergences |
| 1 | detection | Map + name invariants | the rules that must hold (`stated` + `inferred`) |
| 2 | detection | Slither (static) | raw leads |
| 3 | detection | **Fuzz** (Foundry + Echidna) | broken/surviving properties + counterexamples |
| 3b | detection | **Coverage gate** (forge coverage) | HIGH → trust survivors; LOW / `FNDA:0` → inconclusive |
| 3c | detection | **Fork-economic fuzz** (mainnet fork, DeFi) | flash-loan + oracle-skew attacks found with real liquidity |
| 4 | detection | Symbolic (optional) | precise-bug leads |
| 5 | detection | RAG | matches to ~930 real DeFiHackLabs incidents + runnable PoCs |
| 6 | detection | Reason + rank | ordered candidates with attack steps |
| 7 | detection | Emit | `candidates.json` |
| 8 | exploitation | Plan + pick environment | fork vs local decision |
| 9 | exploitation | Scaffold + write attack | a PoC test asserting the break |
| 10 | exploitation | Run + iterate | PASS (confirmed) or give up (refuted) |
| 11 | exploitation | Record | `results/<Cid>.json` + runnable PoC |
| 12 | report | Gather + reconcile | confirmed vs unconfirmed finding set |
| 13 | report | Classify severity | Impact × Likelihood per finding |
| 14 | report | Write + verify | technical report + client summary in `completed-audits/` |

**Everything runs in a sandbox** (local chain or a throwaway mainnet fork) — never against
the live contract. The proof is produced without touching real funds.
