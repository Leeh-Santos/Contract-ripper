---
id: "20230722"
title: Conic Finance 02 — Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/Conic_exp.sol
chains: [ethereum]
loss_usd: 3250000
---

## Invariant broken
Conic Finance 02 — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$3.25M USD$ lost).

## Mechanism
Real on-chain exploit of Conic Finance 02 on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/@ConicFinance/post-mortem-eth-and-crvusd-omnipool-exploits-c9c7fa213a3d
- https://twitter.com/BlockSecTeam/status/1682356244299010049

## DeFiHackLabs
Runnable PoC: src/test/2023-07/Conic_exp.sol
