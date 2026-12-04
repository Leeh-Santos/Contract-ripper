---
id: "20260331"
title: WhalebitOracleManipulation — Algebra spot-price oracle manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/WhalebitOracleManipulation_exp.sol
chains: [polygon]
loss_usd: 824000
---

## Invariant broken
WhalebitOracleManipulation — Algebra spot-price oracle manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$824K USD lost).

## Mechanism
Real on-chain exploit of WhalebitOracleManipulation on polygon. Root cause tagged 'Algebra spot-price oracle manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Algebra spot-price oracle manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2039372077686251787

## DeFiHackLabs
Runnable PoC: src/test/2026-03/WhalebitOracleManipulation_exp.sol
