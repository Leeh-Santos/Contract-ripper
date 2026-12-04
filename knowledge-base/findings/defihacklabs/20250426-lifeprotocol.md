---
id: "20250426"
title: Lifeprotocol — Price Manipulation
class: oracle-manipulation
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-04/Lifeprotocol_exp.sol
chains: [bsc]
loss_usd: 15114000000000
---

## Invariant broken
Lifeprotocol — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$15114 BUSD lost).

## Mechanism
Real on-chain exploit of Lifeprotocol on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2025-04/Lifeprotocol_exp.sol
