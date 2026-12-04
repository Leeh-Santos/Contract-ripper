---
id: "20250623"
title: GradientMakerPool — Price Oracle Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/GradientMakerPool_exp.sol
chains: [ethereum]
loss_usd: 5000
---

## Invariant broken
GradientMakerPool — Price Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$5k USD lost).

## Mechanism
Real on-chain exploit of GradientMakerPool on ethereum. Root cause tagged 'Price Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1340

## DeFiHackLabs
Runnable PoC: src/test/2025-06/GradientMakerPool_exp.sol
