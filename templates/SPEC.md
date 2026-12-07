<!--
  SPEC intake for the detection-agent.  Copy this file to targets/<name>/SPEC.md and
  fill it in from the TEAM's own material — docs, whitepaper, README, audit brief, or a
  call with the devs.  This is the single most valuable input you can give the agent:
  most criticals are protocol-specific business-logic bugs that pattern tools never find,
  and the only way to catch "the code does X but it was SUPPOSED to guarantee Y" is to
  state Y here.  The agent reads this in Step 0, turns each stated invariant into a
  fuzzing property (tagged `stated`, high trust), and flags any place the code
  contradicts this spec as a candidate on its own.

  Leave a section empty if you genuinely have nothing for it — but an empty
  "Stated invariants" section means the agent falls back to INFERRING the rules from the
  code, which is exactly the weak spot this file exists to fix. Keep every invariant
  ONE LINE and testable (something a fuzzer could violate), not marketing.
-->

# SPEC — <protocol name>

## 1. What the protocol is (1–2 paragraphs)
<Plain-language summary from the team's docs: what it does, who uses it, what assets
move. Paste/condense the relevant doc or whitepaper excerpts.>

## 2. Stated invariants  (the team's intended guarantees — the heart of this file)
Rules that must ALWAYS hold, however anyone calls the contract. One line each, testable.
> e.g.
> - A user never redeems more value than they deposited.
> - `pricePerShare` never decreases except on a realized loss event.
> - `sum(backing per asset) ≥ sum(obligations per asset)` for every asset, independently.
> - Only `owner` can move protocol fees.

- <invariant 1>
- <invariant 2>
- <invariant 3>

## 3. Roles & trust assumptions (who is privileged, and what we ASSUME about them)
Who holds each role, what they can do, and what is assumed honest/out-of-threat. A bug
that needs a trusted role to misbehave is lower severity *if* the trust is stated here.
> e.g. `owner` (multisig) — can pause, set oracle, withdraw fees. ASSUMED honest.
>      `validator` — signs mint approvals. ASSUMED honest & available.
>      everyone else — untrusted, may be a fresh unprivileged wallet.

- <role> — <powers> — <trust assumption>

## 4. Threat model (what must NEVER happen, and to whom)
The outcomes that count as a hack. Name the victim and the attacker's capabilities
(flash-loan capital, a second contract, reentrancy, MEV ordering, a griefing goal).
> e.g.
> - A fresh unprivileged wallet must never leave the contract unable to honor an honest
>   user's redeem (insolvency).
> - No caller can mint backing they didn't pay for.
> - A flash-loan-funded attacker must not profit from a single transaction.

- <must-never-happen 1> — victim: <who> — attacker can use: <capabilities>

## 5. External dependencies / integrations
Oracles, tokens (esp. fee-on-transfer / rebasing / non-standard ERC20), AMMs, bridges,
other protocols — and what is assumed about each (e.g. "wstETH is 1:1 non-rebasing in
our accounting", "Chainlink feed is fresh"). Wrong assumptions here are classic criticals.

- <dependency> — <assumption>

## 6. Out of scope / known accepted risks
Things the team has consciously accepted, so the agent doesn't waste a run on them (but
should still note if one is worse than the team thinks).

- <accepted risk>
