---
id: "20241006"
title: SASHAToken — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/SASHAToken_exp.sol
chains: [ethereum]
loss_usd: 249
---

## Invariant broken
SASHAToken — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$249 ETH (~$600K USD) lost).

## Mechanism
Real on-chain exploit of SASHAToken on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xd9fdc7d03eec28fc2453c5fa68eff82d4c297f436a6a5470c54ca3aecd2db17e

## DeFiHackLabs
Runnable PoC: src/test/2024-10/SASHAToken_exp.sol
