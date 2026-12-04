---
id: "20210622"
title: Eleven Finance — Doesn’t burn shares
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-06/Eleven_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Eleven Finance — Doesn’t burn shares — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Eleven Finance. Root cause tagged 'Doesn’t burn shares'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Doesn’t burn shares). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://peckshield.medium.com/eleven-finance-incident-root-cause-analysis-123b5675fa76*/

## DeFiHackLabs
Runnable PoC: src/test/2021-06/Eleven_exp.sol
