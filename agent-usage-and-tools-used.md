# Agents — what they do and the tools they use

A plain description of the three audit agents, the exact tools each uses, and how work
flows between them. Reflects what is **actually built and verified** today.

---

## The pipeline in one line

**detection-agent** finds and ranks suspected bugs using four independent techniques →
**exploitation-agent** takes one and proves it with a runnable test →
**report-agent** turns the confirmed results into a professional client report.

```
SPEC.md ─▶  DETECTION  ─▶  candidates.json  ─▶  EXPLOITATION  ─▶  PoC test + result  ─▶  REPORT  ─▶  two .md deliverables
contract   spec + static + fuzz(+fork) + symbolic + RAG   (prove one)  (PASS = confirmed)   (write up)   under completed-audits/
             ↓ triangulate ↓
          a bug the FUZZER or SYMBOLIC engine already broke
          is promoted to the top, "pre-proven", with a counterexample attached
```

The optional **`SPEC.md`** (team's stated invariants + roles + threat model) is read
first: stated invariants are fuzzed first and trusted more than ones the agent infers
from code, and any code-vs-spec divergence becomes a candidate on its own.

---

## 1. detection-agent

**Job:** read a target contract and produce a **ranked list of concrete, exploitable
candidates** — not a wall of generic warnings. It detects and ranks; it does not write
the final exploit. It combines **four signal sources and triangulates** — no single tool
decides.

### The four passes

| Pass | Tool(s) | What it contributes |
|------|---------|---------------------|
| **0. Spec intake** | `targets/<name>/SPEC.md` (the model reads it) | The team's **stated invariants**, roles/trust and threat model. Stated invariants are fuzzed first and trusted over inferred ones; code that contradicts the spec is a candidate by itself. Optional but the highest-leverage input. |
| **1. Static** | **Slither** | Cheap leads (reentrancy, bad access control, unchecked calls…). Lots of noise — treated as hints, not findings. |
| **2. Dynamic fuzzing** | **Foundry invariant tests** + **Echidna 2.2.6** | The agent *writes properties the protocol must never violate* and the fuzzer fires millions of random call sequences to break them. A broken property is near-proof + a counterexample. |
| **2b. Coverage gate** | `coverage_gate.py` (**forge coverage** / LCOV) | Measures whether the fuzzer actually *reached* the target (per-function `FNDA` hit-counts + line/branch %). A surviving invariant over uncovered code is **inconclusive, not clean** — this stops the false "clean". |
| **2c. Fork-economic** (DeFi, needs RPC) | `fuzz_fork.sh` → `ForkEconomic.t.sol` on a **mainnet fork** | Fuzzes with REAL liquidity: a **flash loan** (Balancer) and a **swap-to-skew** against real pools are fuzzable actions, asserting *no single-tx attacker profit* and *reserves ≥ obligations*. Turns flash-loan/oracle attacks from reasoned-about into **searched-for**. No RPC → skipped (not "clean"). |
| **3. Symbolic** (optional) | **Halmos** / **Mythril** | Exhaustive over input *ranges* — overflow, assertion violations, reachability. Runs if installed; skips cleanly if not. |
| **4. RAG** | `search_kb.py` (vector or BM25) | Matches the *shape* of the bug to historical incidents in the knowledge base. |

Then the agent **reasons** over the call graph, writes the concrete attack steps, and
ranks. **Triangulation is the point:** a Slither flag that *survives* fuzzing is likely a
false positive — *but only if the coverage gate is HIGH over that code*; a fuzzer break
with *no* static flag is still a real bug ranked high.

### Why fuzzing is the strongest pass
Instead of arguing a bug *could* exist, the agent encodes the protocol's rules as
`invariant_*()` / `echidna_*` properties and lets the fuzzer search for a counterexample.
If it finds one, half the exploit is already written (the failing call sequence), and the
candidate goes to the top with `preproven: true`.

### Tools it uses

| Tool | Command | Role |
|------|---------|------|
| Slither | `slither <path> --json -` | Static leads |
| Foundry invariant fuzzer | `forge test` on `Invariant_*.t.sol` | Property-based dynamic search |
| Echidna | `scripts/fuzz.sh` → `echidna … --config echidna.config.yaml` | Property fuzzing |
| Coverage gate | `python3 scripts/coverage_gate.py targets/<name>` (`forge coverage`) | Did the fuzzer reach the code? HIGH/LOW/N/A verdict + zero-hit functions |
| Fork-economic fuzzer | `bash scripts/fuzz_fork.sh targets/<name> --chain <c> --rpc <url>` | Invariant fuzzing on a mainnet fork: flash-loan + oracle-skew actions, economic invariants (DeFi) |
| Halmos / Mythril | `scripts/symbolic.sh <file>` | Symbolic leads (optional) |
| RAG search | `python3 scripts/search_kb.py "<query>"` | Retrieve similar past bugs |
| Read / Grep / Glob / Bash / Write | — | Read source, run tools, emit `candidates.json` |
| The model itself | — | Invariant design, call-graph reasoning, ranking |

**Helper scripts:**
- `scripts/fuzz.sh targets/<name>` — runs Foundry invariant tests + the coverage gate +
  Echidna on the harnesses under `targets/<name>/test/`, prints pass/fail. A FAIL = a
  found bug.
- `scripts/coverage_gate.py targets/<name> [--json]` — `forge coverage`s the invariant
  harnesses, parses LCOV, and prints a HIGH/LOW/N/A verdict with per-function reach so a
  surviving invariant can't be mistaken for "clean" when the fuzzer never ran the code.
- `scripts/fuzz_fork.sh targets/<name> --chain <c> [--rpc <url>] [--block <n>]` — runs the
  fork-economic fuzzer against `ForkEconomic*.t.sol` on a mainnet fork; chain + RPC are
  selectable (falls back to `$ETH_RPC_URL` etc.). Exits with guidance if no RPC/harness.
  Needs an ARCHIVE RPC (Alchemy/Ankr/QuickNode free tier).
- `scripts/symbolic.sh <file.sol> [Contract]` — runs Halmos then Mythril if installed;
  prints "skipped (not installed)" otherwise. Never blocks the pipeline.
- Harness templates: `templates/Invariant.t.sol`, `templates/EchidnaProperties.sol`,
  `echidna.config.yaml`, `templates/ForkEconomic.t.sol` + `templates/ForkAddresses.sol`.

**Output:** `targets/<name>/candidates.json` — ranked, with a `spec` field (SPEC.md |
absent), an `invariants` list tagged `stated`/`inferred`, a `tooling` block recording
which passes ran (including the `coverage` verdict), `preproven` + `evidence` +
`repro_harness` on anything the fuzzer or symbolic engine already broke,
`invariant_provenance` per candidate, and `status: inconclusive` on any candidate resting
on a survivor the coverage gate couldn't vouch for.

---

## 2. exploitation-agent

**Job:** take **one** candidate and *prove* it by writing a Foundry test that makes the
contract break, from a fresh unprivileged wallet. A passing test is the proof.

**What it does (the loop):** plan → decide environment (local deploy vs. mainnet fork) →
scaffold from `templates/Exploit.t.sol` → write the attack + **assert a broken invariant**
→ `forge test` → read the trace → iterate → record the result. If the detection-agent
attached a fuzzer counterexample (`repro_harness`), it starts from that — much of the
work is done.

**Forks only when needed:** `needs_fork = true` → `vm.createSelectFork` copies real
mainnet state (live oracle, real tokens, liquidity). `needs_fork = false` → a plain local
deploy (plus mocks). Ethereal's bug needed no fork.

### Tools it uses

| Tool | Command | Role |
|------|---------|------|
| Foundry `forge` | `forge test -vvvv` | Compile + run the PoC, full traces |
| Anvil fork | `vm.createSelectFork` | Real chain state — *only when needed* |
| PoC template | `templates/Exploit.t.sol` | Starting point |
| DeFiHackLabs | `lib/DeFiHackLabs` (submodule) | Few-shot example PoCs + eval ground truth |
| RAG search | `scripts/search_kb.py` | Mechanism lookup |
| Read / Grep / Glob / Bash / Write / Edit | — | Build and iterate on the PoC |

**The key idea:** the test asserts a rule that is *only false on the broken contract*. If
it passes, the bug is real; if the contract were patched, the same test would fail.

**Output:** a runnable PoC in `targets/<name>/test/` + `results/<Cid>.json`
(`confirmed` / `refuted` / `inconclusive`).

---

## 3. report-agent

**Job:** turn the **confirmed** results into the deliverable a paying client receives — a
report indistinguishable in quality from one by a top firm (Trail of Bits, OpenZeppelin,
Spearbit, ConsenSys Diligence). It **writes**; it does not re-audit and never invents
findings.

**What it does (in order):**
1. **Gather & reconcile** — loads `candidates.json` + every `results/*.json` and builds the
   finding set. A finding is **Confirmed** *only* if its result `status` is `confirmed` and
   a PoC file exists; `refuted` → dropped/"investigated, not exploitable"; `inconclusive`
   and candidates with no result → reported honestly as **Unconfirmed**, never as proven.
2. **Classify severity** — assigns Impact × Likelihood and reads severity off the standard
   matrix (Immunefi / C4 style), stating *both* axes, weighted by the SPEC trust model and
   `invariant_provenance` (stated > inferred).
3. **Establish scope** — pins the exact commit (`git rev-parse HEAD`) and files audited,
   and lists the toolchain actually run (from the `tooling` block), including honest gaps
   (coverage LOW, fork-economic skipped).
4. **Write two files** — a technical report `completed-audits/<YYYY-MM-DD>-<name>.md`
   (disclaimer, executive summary + findings-at-a-glance table, scope & methodology,
   detailed findings worst-first with severity rationale / location / attack path / PoC /
   impact / recommendation, remediation summary, reproduction appendix) and a plain-language
   client summary `completed-audits/audit-<name>.md`.
5. **Verify before hand-off** — re-runs each confirmed PoC; if one no longer passes, the
   finding is NOT called confirmed and the discrepancy is flagged.

### Tools it uses

| Tool | Command | Role |
|------|---------|------|
| Read / Grep / Glob | — | Gather candidates, results, PoCs, SPEC.md, source |
| Foundry `forge` | `forge test --match-path <poc> -vvvv` | Re-run each confirmed PoC to verify it still passes |
| Git | `git rev-parse HEAD` / `git log -1 --format=%h` | Pin the exact commit/scope audited |
| `date +%F` | — | Date the report |
| Write / Edit | — | Emit the two `completed-audits/` deliverables |
| The model itself | — | Severity reasoning, write-up, reconciliation |

**The key discipline:** *never present an unproven finding as confirmed.* "Confirmed"
requires a passing PoC; everything else is explicitly **Unconfirmed** / **Theoretical**
with its evidence and open questions stated. Gaps (low coverage, skipped passes) are
reported in Scope & Methodology — a clean report that hid an un-searched surface is a lie
by omission.

**Output:** exactly two files under `completed-audits/` — `<YYYY-MM-DD>-<name>.md`
(technical, for engineers) and `audit-<name>.md` (plain-language, for decision-makers).

---

## RAG retrieval — vector or BM25 (automatic)

`search_kb.py` prefers **semantic vector search** and falls back to keyword **BM25** when
no embedding backend is configured. Backend is auto-resolved by `scripts/embeddings.py`:

| Priority | Backend | Enable by |
|----------|---------|-----------|
| 1 | Voyage AI (`voyage-3`) | `export VOYAGE_API_KEY=…` |
| 2 | OpenAI (`text-embedding-3-small`) | `export OPENAI_API_KEY=…` |
| 3 | Local (`all-MiniLM-L6-v2`, no network) | `pip install sentence-transformers` |
| 4 | **BM25** (default, stdlib only) | nothing — always works |

Rebuild the index after adding findings: `python3 scripts/ingest.py` (it builds the BM25
index always, and the vector index too if a backend is available). `search_kb.py` prints
which backend served each query. **Privacy:** API backends send text to an external
service — fine for the public knowledge base; for a private engagement use the local
backend (no network) or stay on BM25.

---

## Worked example — Ethereal (verified)

1. **Detection** ran Slither (its reentrancy reports triaged out as false positives),
   queried the knowledge base, and reasoned over the ETH-vs-wstETH pools → **4 ranked
   candidates**, top = the shared fee-counter accounting bug (C1, High).
2. **Fuzzing corroboration** — a Foundry invariant harness encoding *"native ETH held ≥
   ETH owed to outstanding ETH gems"* was **broken automatically by the fuzzer**, which
   printed a minimal 3-call counterexample (`armWstFees → mintEth → withdrawFees` →
   0.95 ETH < 1.0 ETH owed). No hand-written attack path.
3. **Exploitation** took C1 (`needs_fork = false`), deployed Ethereal + a 1:1 mock
   wstETH, and wrote `targets/ethereal/test/C1.t.sol` asserting the solvency break — it
   **passes**: contract left with 0.9 ETH vs 1.0 owed, victim `redeem()` reverts.
4. **Report** reconciled the result (C1 = confirmed, PoC passing), classified it
   High (Impact High × Likelihood Medium), pinned the commit, and wrote the two
   deliverables — `completed-audits/2026-11-27-ethereal.md` (technical) and
   `completed-audits/audit-ethereal.md` (client summary).

Run them yourself:
```bash
forge test --match-path targets/ethereal/test/C1.t.sol -vvvv              # hand-written PoC → PASS
forge test --match-path targets/ethereal/test/Invariant_solvency.t.sol    # fuzzer → FAIL (finds the bug)
bash scripts/fuzz.sh targets/ethereal                                     # integrated fuzzing pass
```

---

## Toolchain status (this machine)

| Tool | Status |
|------|--------|
| forge / anvil | ✅ installed |
| slither | ✅ 0.11.3 |
| echidna | ✅ 2.2.6 |
| halmos | ⬜ optional — `pip install halmos` |
| mythril (`myth`) | ⬜ optional — `pipx install mythril` |
| vector embeddings | ⬜ optional — set an API key or `pip install sentence-transformers` (BM25 works meanwhile) |

---

## Two-layer reminder

The agents are small `.md` reasoning files; the **data** (DeFiHackLabs PoCs + the audit
knowledge base) is what grows. Adding findings or incidents makes the agents smarter
without changing the agents themselves — they only ever call `search_kb.py`, `fuzz.sh`,
`fuzz_fork.sh`, `coverage_gate.py`, `symbolic.sh`, and read the submodule. The
report-agent adds no new data layer — it consumes what detection + exploitation produced
and writes the deliverable.
