---
id: "20240910"
title: Caterpillar_Coin_CUT — Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/Caterpillar_Coin_CUT_exp.sol
chains: [bsc]
loss_usd: 1400000
---

## Invariant broken
Caterpillar_Coin_CUT — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$1.4M USD lost).

## Mechanism
Real on-chain exploit of Caterpillar_Coin_CUT on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.certik.com/zh-CN/resources/blog/caterpillar-coin-cut-token-incident-analysis

## DeFiHackLabs
Runnable PoC: src/test/2024-09/Caterpillar_Coin_CUT_exp.sol
