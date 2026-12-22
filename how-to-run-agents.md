# How to run the agents — a smart-contract audit, end to end

A practical runbook: from "I have a contract" to "I have a proven, written-up finding".
For how the agents get *loaded* / reused in other repos, see `how-to-use.md`; for the
step-by-step of what each agent does internally, see `agents-steps.md`.

Three agents run back to back:
- **detection-agent** — reads the contract, runs the tool pipeline, emits a ranked
  `candidates.json`. It finds and ranks; it does **not** write the final exploit.
- **exploitation-agent** — takes **one** candidate and *proves* it with a runnable
  Foundry PoC. A passing test is the proof.
- **report-agent** — turns the confirmed results into a professional client report.

```
SPEC.md + contract ─▶ detection-agent ─▶ candidates.json ─▶ exploitation-agent ─▶ PoC + result ─▶ report-agent ─▶ client report
```

---

## 0. TL;DR (the happy path)

```bash
# one-time
bash scripts/setup.sh                      # submodules + builds the RAG knowledge base
export ETH_RPC_URL=<alchemy-archive-url>   # only needed for fork / economic / exploit runs

# per audit
mkdir -p targets/foo/src
cp ~/the-contract.sol targets/foo/src/
cp templates/SPEC.md   targets/foo/SPEC.md   # then FILL IT IN (biggest lever on find rate)
```
Then, in Claude Code from inside this repo:
> **"Audit `targets/foo` with the detection-agent."**
> review `targets/foo/candidates.json`, then:
> **"Prove candidate C1 with the exploitation-agent."**
> then:
> **"Run the report-agent on `targets/foo`."**

That's it. The rest of this file explains each step and how to drive it well.

---

## 1. One-time setup

```bash
bash scripts/setup.sh
```
This initialises the submodules (forge-std, OpenZeppelin, **DeFiHackLabs**), regenerates
the historical-exploit corpus (`scripts/ingest_defihacklabs.py` → ~930 findings), and
builds the search index (`scripts/ingest.py`). Verify the toolchain:

```bash
forge --version && slither --version && echidna --version && python3 --version
```

Optional extras (the pipeline degrades gracefully without them):

- `pip install halmos` / `pipx install mythril` — enables the symbolic pass.
- An **archive** RPC (Alchemy/Ankr/QuickNode free tier) — enables fork + fork-economic +
  exploitation fork runs. Set it once:
  ```bash
  export ETH_RPC_URL="https://eth-mainnet.g.alchemy.com/v2/<key>"   # keep this secret
  ```
  (For other chains: `ARB_RPC_URL`, `OPT_RPC_URL`, `BASE_RPC_URL`, `POLYGON_RPC_URL`,
  `BSC_RPC_URL`.)

Confirm the agents are loaded (run Claude Code from inside this repo):
```
/agents        # should list detection-agent and exploitation-agent
```

---

## 2. Stage the target

Lay the engagement out under `targets/<name>/`:

```
targets/foo/
├── src/
│   └── Foo.sol          # the contract(s) under audit
└── SPEC.md              # STRONGLY recommended — see below
```

```bash
mkdir -p targets/foo/src
cp /path/to/Foo.sol targets/foo/src/
```

If the contract imports OpenZeppelin / solmate etc., make sure the import resolves — this
repo already remaps `openzeppelin-contracts/` and `forge-std/` (see `remappings.txt`). Get
it compiling early:
```bash
forge build targets/foo/src/Foo.sol
```

### Write a `SPEC.md` (this is the single biggest lever)
```bash
cp templates/SPEC.md targets/foo/SPEC.md
```
Fill it from the **team's own** material: a plain summary, the **stated invariants**
(the rules that must always hold), roles & trust assumptions, and a threat model (what
must never happen, and to whom). Most criticals are protocol-specific business-logic bugs
that no tool catches — the only way the agent finds "the code does X but it was supposed
to guarantee Y" is if you state Y here. Without a SPEC the agent *infers* the rules from
the code (weaker). See `targets/ethereal/SPEC.md` for a filled example.

---

## 3. Run the detection-agent

In Claude Code, from inside this repo, just ask:

> **"Run the detection-agent on `targets/foo`."**

(or `@detection-agent audit targets/foo`). You can add context in words if you have no
SPEC.md: *"it's an ERC-4626 vault; pricePerShare must never drop except on a loss."*

What it does, in order (full detail in `agents-steps.md`):
0. **Spec intake** — reads `SPEC.md`; stated invariants become high-trust properties and
   any code-vs-spec contradiction becomes a candidate on its own.
1. **Map** the contract; write down the invariants (`stated` + `inferred`).
2. **Static** — Slither leads (kept only if they map to real loss).
3. **Fuzz** — writes Foundry `invariant_*` / Echidna properties and runs
   `bash scripts/fuzz.sh targets/foo`. A broken property is a near-proven bug with a
   free counterexample.
3b. **Coverage gate** — `scripts/coverage_gate.py` checks the fuzzer actually *reached*
   the code; a survivor over un-covered code is `inconclusive`, not clean.
3c. **Fork-economic** (DeFi, needs RPC) — see §5.
4. **Symbolic** (if halmos/myth installed).
5. **RAG** — matches the bug shape against the ~930-incident knowledge base.
6–7. **Reason, rank, emit** `targets/foo/candidates.json`.

**Output:** `targets/foo/candidates.json` and the harnesses it wrote under
`targets/foo/test/` (reusable).

---

## 4. Review the candidates

Open `targets/foo/candidates.json`. Each candidate carries: `severity`, `confidence`,
`mechanism`, `attack_steps`, `invariant_broken` + `invariant_provenance` (`stated` is
stronger than `inferred`), `needs_fork`, and — if a tool already broke it — `preproven:
true` with the counterexample in `repro_harness`.

Read the `tooling` block too: it records which passes ran, the **coverage** verdict, and
the **fork_economic** status. Sanity rules:
- A `preproven` / `stated`-invariant break at the top = go prove it first.
- `status: inconclusive` means the fuzzer under-reached — not a clean bill.
- If `coverage` is LOW or `fork_economic` is "skipped (no RPC)", the economic/uncovered
  surface was **not** searched — don't treat the target as clean.

Pick the candidate you want proven (usually the top one).

---

## 5. Run the exploitation-agent (prove one candidate)

> **"Prove candidate C1 from `targets/foo/candidates.json` with the exploitation-agent."**

It will: plan → decide environment (`needs_fork`) → scaffold from
`templates/Exploit.t.sol` → write the attack and assert a broken invariant → `forge test`
→ read the trace → iterate → record the result. A fresh **unprivileged** wallet only.

- **`needs_fork: false`** → local deploy (+ mocks). No RPC needed.
- **`needs_fork: true`** → forks mainnet at a pinned block; **requires `ETH_RPC_URL`**.

**Outputs:**
- a runnable PoC at `targets/foo/test/C1.t.sol`,
- `targets/foo/results/C1.json` with `status`: `confirmed` / `refuted` / `inconclusive`.

Re-verify yourself at any time:
```bash
forge test --match-path targets/foo/test/C1.t.sol -vvvv
```
A valid PoC **passes on the broken contract and would fail on a fixed one** — that's the
proof.

### Fork-economic pass (DeFi flash-loan / oracle attacks)
Local fuzzing with mocks can't find attacks that need real liquidity. For a DeFi target,
copy the fork harness, fill its 4 TODOs, and run it on a fork (chain + RPC selectable):
```bash
cp templates/ForkEconomic.t.sol templates/ForkAddresses.sol targets/foo/test/
# edit targets/foo/test/ForkEconomic.t.sol: TARGET, PROFIT_TOKEN, _attackBody, obligations
bash scripts/fuzz_fork.sh targets/foo --chain ethereum --rpc "$ETH_RPC_URL" --block 18900000
```
It gives the fuzzer a real flash loan + a swap-to-skew action and asserts *no single-tx
attacker profit* and *reserves ≥ obligations*. A break = a pre-evidenced
flash-loan/oracle candidate.

---

## 6. Write the audit report (report-agent)

Hand the audit to the **report-agent** — the third agent. It reads `candidates.json`,
every `results/*.json`, the PoCs, `SPEC.md` and the source, then writes two deliverables
under `completed-audits/`:

> **"Run the report-agent on `targets/foo`."**

- `completed-audits/<YYYY-MM-DD>-foo.md` — the **technical report** (exec summary +
  findings-at-a-glance table, scope & methodology, detailed findings worst-first,
  remediation summary, reproduction appendix).
- `completed-audits/audit-foo.md` — the **client-facing summary** in plain language.

It classifies every finding by an **impact × likelihood** matrix, re-runs each PoC to
confirm it still passes, and — crucially — **never presents an unproven candidate as
confirmed** (`refuted`/`inconclusive`/no-result findings are labelled Unconfirmed, and a
LOW coverage gate or a skipped fork-economic pass is disclosed in Scope/Methodology, not
hidden). It writes up only what detection + exploitation produced; it does not re-audit.

See `completed-audits/2026-11-27-ethereal.md` (technical) and `audit-ethereal.md`
(client summary) for the house format the agent follows.

---

## 7. Fix review (optional, after the team patches)

The invariant/PoC harnesses are regression tests. After a fix, re-run them against the
patched contract: a correct patch makes the exploit PoC **fail** and the invariant
**survive** (under a HIGH coverage gate). That's your remediation check.

---

## Worked example — Ethereal (already in the repo)

```bash
# detection found 4 candidates; C1 (High) = shared `fees` mixes ETH & wstETH units
cat targets/ethereal/candidates.json

# the fuzzer independently broke the solvency invariant (dynamic proof)
forge test --match-path targets/ethereal/test/Invariant_solvency.t.sol      # FAILS = bug found

# the exploitation-agent's PoC proves the drain
forge test --match-path targets/ethereal/test/C1.t.sol -vvvv                 # PASSES = confirmed

# the full integrated fuzzing pass (invariants + coverage gate + echidna)
bash scripts/fuzz.sh targets/ethereal
```
See `targets/ethereal/SPEC.md` for how a stated invariant would have aimed the fuzzer
straight at C1.

---

## Command reference

| Command | Does |
|---------|------|
| `bash scripts/setup.sh` | One-time: submodules + build the RAG knowledge base |
| `python3 scripts/ingest_defihacklabs.py` | Regenerate the historical-exploit corpus from the submodule |
| `python3 scripts/ingest.py` | Rebuild the search index after adding findings |
| `python3 scripts/search_kb.py "<bug shape>" -k 5` | Query the knowledge base directly |
| `bash scripts/fuzz.sh targets/<name>` | Foundry invariants + coverage gate + Echidna |
| `python3 scripts/coverage_gate.py targets/<name>` | Fuzzing coverage verdict (HIGH/LOW/N/A) |
| `bash scripts/fuzz_fork.sh targets/<name> --chain <c> --rpc <url> [--block <n>]` | Fork-economic fuzzing (DeFi) |
| `bash scripts/symbolic.sh targets/<name>/src/<f>.sol` | Halmos/Mythril (optional) |
| `forge test --match-path targets/<name>/test/<C>.t.sol -vvvv` | Run/re-verify a PoC |

---

## Troubleshooting

- **"agents not found" / `/agents` empty** — run Claude Code from inside this repo (or
  `--add-dir` it); agents live in `.claude/agents/`.
- **Contract won't compile** — check imports resolve via `remappings.txt`; pin the solc
  version if needed (this repo uses 0.8.28). OpenZeppelin is pinned to v5.0.2 on purpose.
- **Fork test errors ("missing trie node" / state not available)** — your RPC isn't an
  **archive** node, or the block is too old for it. Use an archive endpoint.
- **`fuzz_fork.sh` says "No RPC URL"** — pass `--rpc` or `export ETH_RPC_URL`. This is a
  skip, not a clean result.
- **A fuzz invariant "passes" suspiciously fast** — check the coverage gate. A handler
  whose calls silently revert yields green runs over 0% coverage (`FNDA:0`); fix the
  handler and re-run before trusting it.
- **Keep secrets out of git** — RPC URLs/keys go in env vars or `.env` (already
  gitignored), never in a tracked file or a shared report.
