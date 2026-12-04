---
id: "20260222"
title: LAXO Token — Incorrect Burn Logic
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-02/LAXO_Token_exp.sol
chains: [bsc]
loss_usd: 137000
---

## Invariant broken
LAXO Token — Incorrect Burn Logic — an attacker extracted value the protocol's accounting assumed was safe
(~$137K US$ lost).

## Mechanism
Real on-chain exploit of LAXO Token on bsc. Root cause tagged 'Incorrect Burn Logic'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect Burn Logic). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/CertiKAlert/status/2027317095420072317

## DeFiHackLabs
Runnable PoC: src/test/2026-02/LAXO_Token_exp.sol
