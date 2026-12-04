---
id: "20260909"
title: BeatXswap
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/BeatXswap_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
BeatXswap — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
slot0 spot-price oracle with no TWAP guard drains vesting BTX reserves

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/BeatXswap_exp.sol
