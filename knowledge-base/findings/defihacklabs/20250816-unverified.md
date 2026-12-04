---
id: "20250816"
title: unverified — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/unverified_d132_exp.sol
chains: [polygon]
loss_usd: 3131
---

## Invariant broken
unverified — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$3,131.11 DAI lost).

## Mechanism
Real on-chain exploit of unverified on polygon. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1675

## DeFiHackLabs
Runnable PoC: src/test/2025-08/unverified_d132_exp.sol
