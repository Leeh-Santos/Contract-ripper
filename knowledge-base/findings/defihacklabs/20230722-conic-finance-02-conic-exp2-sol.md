---
id: "20230722"
title: Conic Finance 02 — Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/Conic_exp2.sol
chains: [ethereum]
loss_usd: 3000000
---

## Invariant broken
Conic Finance 02 — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$3M USD$ lost).

## Mechanism
Real on-chain exploit of Conic Finance 02 on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1682346827939717120

## DeFiHackLabs
Runnable PoC: src/test/2023-07/Conic_exp2.sol
