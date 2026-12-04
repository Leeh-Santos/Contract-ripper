---
id: "20250307"
title: StackMarket — Business Logic Flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/StackMarket_exp.sol
chains: [base]
loss_usd: 0
---

## Invariant broken
StackMarket — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$0.56 WETH lost).

## Mechanism
Real on-chain exploit of StackMarket on base. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/575

## DeFiHackLabs
Runnable PoC: src/test/2025-03/StackMarket_exp.sol
