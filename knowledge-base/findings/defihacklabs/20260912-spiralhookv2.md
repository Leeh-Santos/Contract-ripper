---
id: "20260912"
title: SpiralHookV2
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/SpiralHookV2_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
SpiralHookV2 — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Uniswap V4 spot-price borrow plus tx.origin-keyed same-block guard bypass

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/SpiralHookV2_exp.sol
