# Agents — what they do and the tools they use

A plain description of the two audit agents, the exact tools each one uses, and how work
flows from one to the other. Reflects what is **actually built** today (not aspirational).

---

## The pipeline in one line

**detection-agent** finds and ranks suspected bugs → **exploitation-agent** takes one
and tries to actually break the contract with a runnable test.

```
contract ──▶  DETECTION  ──▶  candidates.json  ──▶  EXPLOITATION  ──▶  PoC test + result
              (find & rank)      (ranked list)        (prove one)        (PASS = confirmed)
```

---

## 1. detection-agent

**Job:** read a target contract and produce a **ranked list of concrete, exploitable
candidate vulnerabilities** — not a wall of generic warnings. It detects and ranks; it
does **not** write exploits.

**What it actually does, in order:**
1. **Maps the contract** — entry points, who's trusted vs. open to anyone, where value
   moves, external calls, and the protocol's core invariants (the rules that must always
   hold).
2. **Runs Slither** (static analysis) as a *lead generator*, then filters out the noise
   and false positives.
3. **Retrieves similar known bugs** from the knowledge base via RAG
   (`scripts/search_kb.py`) — matching the *shape* of the bug against past incidents.
4. **Reasons over the call graph** — for each candidate it writes the exact step-by-step
   path an unprivileged attacker takes to break an invariant.
5. **Ranks and writes** `targets/<name>/candidates.json` (each candidate has severity,
   confidence, the broken invariant, attack steps, and whether it needs a mainnet fork).

**Tools it uses:**

| Tool | Used for |
|------|----------|
| **Slither** (`slither`) | Static analysis — flags reentrancy, bad access control, unchecked calls, etc. (leads, then triaged) |
| **RAG search** (`python3 scripts/search_kb.py`) | Retrieve similar historical findings from the knowledge base (Sherlock/Cantina/Solodit/SWC) |
| **Knowledge base taxonomy** (`knowledge-base/taxonomy/vuln-classes.md`) | Checklist of attack classes to look for |
| **Read / Grep / Glob** | Read and search the contract source |
| **Bash** | Run Slither and the search script |
| **Write** | Emit `candidates.json` |
| **LLM reasoning (the model itself)** | Invariant analysis, call-graph tracing, ranking — this is the part Slither can't do |

> **Not currently used:** Echidna / fuzzing. The design leaves room for it (fuzzing would
> strengthen detection), but it is **not wired in** today. Detection = Slither + RAG +
> model reasoning.

**Output:** `targets/<name>/candidates.json` — the ranked handoff to exploitation.

---

## 2. exploitation-agent

**Job:** take **one** candidate and *prove* it by writing a test that makes the contract
break — starting from a fresh, unprivileged wallet. A passing test is the proof.

**What it actually does (the loop):**
1. **Plans** the attack and decides the environment:
   - **Local deploy** when the bug is self-contained (pure logic/accounting) →
     `needs_fork = false`.
   - **Mainnet fork** (a copy of real chain state at a chosen block) when the bug needs
     real on-chain state — a live oracle, real tokens, existing liquidity →
     `needs_fork = true`.
2. **Scaffolds** a Foundry test from `templates/Exploit.t.sol`.
3. **Writes the attack** — funds a fake attacker/victim, performs the steps, and
   **asserts a broken invariant** (e.g. "contract holds less than it owes users").
4. **Runs `forge test`**, reads the failure trace, and **iterates** — fix imports, pin a
   different block, add approvals, adjust the sequence — until it passes or it gives up.
5. **Writes the result** to `targets/<name>/results/<Cid>.json` and leaves the runnable
   PoC in `targets/<name>/test/<Cid>.t.sol`.

**Tools it uses:**

| Tool | Used for |
|------|----------|
| **Foundry `forge`** (`forge test`, `forge build`) | Compile and run the PoC; `-vvvv` gives full execution traces |
| **Anvil fork** (`vm.createSelectFork`) | Copy real mainnet state at a block — *only when `needs_fork = true`* |
| **PoC template** (`templates/Exploit.t.sol`) | Starting point for the exploit test |
| **DeFiHackLabs** (`lib/DeFiHackLabs`, submodule) | Few-shot examples of real exploit PoCs; also used as eval ground truth |
| **RAG search** (`scripts/search_kb.py`) | Look up mechanism details when writing the attack |
| **Read / Grep / Glob** | Read the contract, the candidate, and example PoCs |
| **Bash** | Run `forge` |
| **Write / Edit** | Create and iterate on the PoC file |

**The key idea:** the test asserts a rule that is **only false on the broken contract**.
So if the test passes, the bug is real; if the contract were patched, the same test would
fail. That's what makes it a proof, not a demo.

**Output:** a runnable PoC + `results/<Cid>.json` (status: `confirmed` / `refuted` /
`inconclusive`).

---

## Worked example — what ran on Ethereal (27 Nov 2026)

1. **Detection** ran Slither (its reentrancy reports were triaged out as false positives —
   the `nonReentrant` guard + correct ordering make them non-exploitable), queried the
   knowledge base, and reasoned about the ETH vs wstETH value pools. It produced **4
   ranked candidates** in `targets/ethereal/candidates.json`, top one being the shared
   fee-counter accounting bug (C1, High).
2. **Exploitation** took **C1**, decided `needs_fork = false` (pure accounting — no real
   wstETH needed), deployed `Ethereal` + a **1:1 mock wstETH** locally, and wrote
   `targets/ethereal/test/C1.t.sol`. It asserted the invariant *"ETH held ≥ ETH owed to
   users."* The test **passed** on the first iteration: contract left with 0.9 ETH vs 1.0
   ETH owed, and the victim's honest `redeem()` reverts. Confirmed loss-of-funds.

Run it yourself:
```bash
forge test --match-path targets/ethereal/test/C1.t.sol -vvvv   # expect [PASS]
```

---

## Two-layer reminder

The agents are small `.md` reasoning files; the **data** (DeFiHackLabs PoCs + the audit
knowledge base) is what grows. Adding more findings or incidents makes the agents smarter
**without changing the agents themselves** — they only ever call `search_kb.py` and read
the submodule.

## Possible future tools (not built yet)

- **Echidna / Foundry invariant fuzzing** in detection — auto-search for invariant
  violations before handing candidates to exploitation.
- **Mythril / Halmos** (symbolic execution) as additional detection leads.
- **A real vector DB** behind `search_kb.py` (today it's a stdlib BM25 index).
