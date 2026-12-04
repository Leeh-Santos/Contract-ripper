---
id: "20240610"
title: UwULend — Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-06/UwuLend_Second_exp.sol
chains: [ethereum]
loss_usd: 3700000
---

## Invariant broken
UwULend — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$3.7M lost).

## Mechanism
Real on-chain exploit of UwULend on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x9235e0662e230bdfa94f56f4932fd09a95fea17e4b9b44a4f40a59449e216110

## DeFiHackLabs
Runnable PoC: src/test/2024-06/UwuLend_Second_exp.sol
