---
id: "20250318"
title: unverified — Business Logic Flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/unverified_3f27_exp.sol
chains: [avalanche]
loss_usd: 0
---

## Invariant broken
unverified — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$0.40 WAVAX lost).

## Mechanism
Real on-chain exploit of unverified on avalanche. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/624

## DeFiHackLabs
Runnable PoC: src/test/2025-03/unverified_3f27_exp.sol
