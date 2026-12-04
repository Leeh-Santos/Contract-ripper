---
id: "20260623"
title: RoyalRoyalties
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/RoyalRoyalties_exp.sol
chains: [polygon]
loss_usd: 261162
---

## Invariant broken
RoyalRoyalties — an attacker extracted value the protocol's accounting assumed was safe
(~$261,162.93 USDC lost).

## Mechanism
Zero-amount ERC1155 batch transfer inflated Royal LDA tier balance

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/2069596801725002121

## DeFiHackLabs
Runnable PoC: src/test/2026-06/RoyalRoyalties_exp.sol
