---
id: "20250805"
title: MyCoinMaster — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/MyCoinMaster_exp.sol
chains: [bsc]
loss_usd: 653
---

## Invariant broken
MyCoinMaster — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$653.49 USD lost).

## Mechanism
Real on-chain exploit of MyCoinMaster on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1628

## DeFiHackLabs
Runnable PoC: src/test/2025-08/MyCoinMaster_exp.sol
