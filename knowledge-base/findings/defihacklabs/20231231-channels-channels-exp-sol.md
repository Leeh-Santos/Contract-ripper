---
id: "20231231"
title: Channels — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/Channels_exp.sol
chains: [bsc]
loss_usd: 4400
---

## Invariant broken
Channels — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$4.4K lost).

## Mechanism
Real on-chain exploit of Channels on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xcf729a9392b0960cd315d7d49f53640f000ca6b8a0bd91866af5821fdf36afc5

## DeFiHackLabs
Runnable PoC: src/test/2023-12/Channels_exp.sol
