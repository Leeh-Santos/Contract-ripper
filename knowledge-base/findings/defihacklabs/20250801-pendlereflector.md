---
id: "20250801"
title: PendleReflector — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/PendleReflector_exp.sol
chains: [arbitrum]
loss_usd: 2304
---

## Invariant broken
PendleReflector — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$2304.18 USD lost).

## Mechanism
Real on-chain exploit of PendleReflector on arbitrum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1596

## DeFiHackLabs
Runnable PoC: src/test/2025-08/PendleReflector_exp.sol
