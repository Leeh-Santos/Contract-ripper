---
id: "20250200"
title: PeapodsFinance
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/PeapodsFinance_exp.sol
chains: [ethereum]
loss_usd: 3500
---

## Invariant broken
PeapodsFinance — an attacker extracted value the protocol's accounting assumed was safe
(~$3,500 lost).

## Mechanism
Real on-chain exploit of PeapodsFinance on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://blog.solidityscan.com/peapods-finance-hack-analysis-bdc5432107a5

## DeFiHackLabs
Runnable PoC: src/test/2025-02/PeapodsFinance_exp.sol
