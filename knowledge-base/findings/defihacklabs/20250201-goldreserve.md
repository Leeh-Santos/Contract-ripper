---
id: "20250201"
title: GoldReserve — Business Logic Flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/GoldReserve_exp.sol
chains: [bsc]
loss_usd: 12740000000
---

## Invariant broken
GoldReserve — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$12.74 BNB lost).

## Mechanism
Real on-chain exploit of GoldReserve on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/434

## DeFiHackLabs
Runnable PoC: src/test/2025-02/GoldReserve_exp.sol
