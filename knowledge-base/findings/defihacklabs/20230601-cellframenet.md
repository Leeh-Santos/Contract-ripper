---
id: "20230601"
title: Cellframenet — Calculation issues during liquidity migration
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/Cellframe_exp.sol
chains: [bsc]
loss_usd: 76000
---

## Invariant broken
Cellframenet — Calculation issues during liquidity migration — an attacker extracted value the protocol's accounting assumed was safe
(~$76K USD$ lost).

## Mechanism
Real on-chain exploit of Cellframenet on bsc. Root cause tagged 'Calculation issues during liquidity migration'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Calculation issues during liquidity migration). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/numencyber/status/1664132985883615235?cxt=HHwWhoDTqceImJguAAAA

## DeFiHackLabs
Runnable PoC: src/test/2023-06/Cellframe_exp.sol
