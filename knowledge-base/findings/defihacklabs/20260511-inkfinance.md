---
id: "20260511"
title: INKFinance — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/INKFinance_exp.sol
chains: [polygon]
loss_usd: 140000
---

## Invariant broken
INKFinance — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$140K lost).

## Mechanism
Real on-chain exploit of INKFinance on polygon. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.cryptotimes.io/2026/05/11/ink-finance-exploited-on-polygon-140k-usdt-drained-in-flash-loan-attack/

## DeFiHackLabs
Runnable PoC: src/test/2026-05/INKFinance_exp.sol
