---
id: "20250614"
title: TSAggregatorGeneric — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/TSAggregatorGeneric_exp.sol
chains: [bsc]
loss_usd: 1300
---

## Invariant broken
TSAggregatorGeneric — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$1,300.00 USDT lost).

## Mechanism
Real on-chain exploit of TSAggregatorGeneric on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1278

## DeFiHackLabs
Runnable PoC: src/test/2025-06/TSAggregatorGeneric_exp.sol
