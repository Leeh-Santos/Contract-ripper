---
id: "20240215"
title: DualPools — precision truncation
class: rounding-precision
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/DualPools_exp.sol
chains: [bsc]
loss_usd: 42000
---

## Invariant broken
DualPools — precision truncation — an attacker extracted value the protocol's accounting assumed was safe
(~$42000 USD lost).

## Mechanism
Real on-chain exploit of DualPools on bsc. Root cause tagged 'precision truncation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: precision truncation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://lunaray.medium.com/dualpools-hack-analysis-5209233801fa

## DeFiHackLabs
Runnable PoC: src/test/2024-02/DualPools_exp.sol
