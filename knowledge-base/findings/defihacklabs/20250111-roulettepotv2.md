---
id: "20250111"
title: RoulettePotV2 — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-01/RoulettePotV2_exp.sol
chains: [bsc]
loss_usd: 28000
---

## Invariant broken
RoulettePotV2 — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$28K lost).

## Mechanism
Real on-chain exploit of RoulettePotV2 on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/1878008055717376068

## DeFiHackLabs
Runnable PoC: src/test/2025-01/RoulettePotV2_exp.sol
