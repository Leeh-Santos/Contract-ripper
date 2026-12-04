---
id: "20260627"
title: CookFinanceIssuance — Price Oracle Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/CookFinanceIssuance_exp.sol
chains: [bsc]
loss_usd: 50000
---

## Invariant broken
CookFinanceIssuance — Price Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$50,000 USD lost).

## Mechanism
Real on-chain exploit of CookFinanceIssuance on bsc. Root cause tagged 'Price Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2071497001443770684

## DeFiHackLabs
Runnable PoC: src/test/2026-06/CookFinanceIssuance_exp.sol
