---
id: "20230809"
title: EarningFram — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-08/EarningFram_exp.sol
chains: [ethereum]
loss_usd: 286000
---

## Invariant broken
EarningFram — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$286K USD$ lost).

## Mechanism
Real on-chain exploit of EarningFram on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1689182459269644288

## DeFiHackLabs
Runnable PoC: src/test/2023-08/EarningFram_exp.sol
