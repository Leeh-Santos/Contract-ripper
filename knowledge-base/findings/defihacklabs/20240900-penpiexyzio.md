---
id: "20240900"
title: Penpiexyzio
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/Penpiexyzio_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Penpiexyzio — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Penpiexyzio. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2024-09/Penpiexyzio_exp.sol
