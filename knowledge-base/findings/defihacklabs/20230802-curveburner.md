---
id: "20230802"
title: CurveBurner — Lack Slippage Protection
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-08/CurveBurner_exp.sol
chains: [ethereum]
loss_usd: 36000
---

## Invariant broken
CurveBurner — Lack Slippage Protection — an attacker extracted value the protocol's accounting assumed was safe
(~$36k USD$ lost).

## Mechanism
Real on-chain exploit of CurveBurner on ethereum. Root cause tagged 'Lack Slippage Protection'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack Slippage Protection). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/@Hypernative/exotic-culinary-hypernative-systems-caught-a-unique-sandwich-attack-against-curve-finance-6d58c32e436b

## DeFiHackLabs
Runnable PoC: src/test/2023-08/CurveBurner_exp.sol
