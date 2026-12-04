---
id: "20231211"
title: GoodCompound — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/GoodCompound_exp.sol
chains: [ethereum]
loss_usd: 13000
---

## Invariant broken
GoodCompound — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$13K (250 COMP Token) lost).

## Mechanism
Real on-chain exploit of GoodCompound on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2023-12/GoodCompound_exp.sol
