---
id: "20250224"
title: INVISTECH — Pair Tax Price Manipulation
class: oracle-manipulation
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/INVISTECH_exp.sol
chains: [bsc]
loss_usd: 5140000000
---

## Invariant broken
INVISTECH — Pair Tax Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$5.14 BNB lost).

## Mechanism
Real on-chain exploit of INVISTECH on bsc. Root cause tagged 'Pair Tax Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Pair Tax Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/515

## DeFiHackLabs
Runnable PoC: src/test/2025-02/INVISTECH_exp.sol
