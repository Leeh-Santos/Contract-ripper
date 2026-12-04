---
id: "20260930"
title: PositionManager
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/PositionManager_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
PositionManager — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
deposit values the vault's existing USDT at the manipulable PancakeSwap V3 spot price, so crashing the spot before depositing mints inflated shares that withdraw redeems in the same transaction

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/PositionManager_exp.sol
