---
id: "20230405"
title: Sentiment — Read-Only-Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-04/Sentiment_exp.sol
chains: [arbitrum]
loss_usd: 0
---

## Invariant broken
Sentiment — Read-Only-Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Sentiment on arbitrum. Root cause tagged 'Read-Only-Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Read-Only-Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1643417467879059456
- https://twitter.com/spreekaway/status/1643313471180644360
- https://medium.com/coinmonks/theoretical-practical-balancer-and-read-only-reentrancy-part-1-d6a21792066c

## DeFiHackLabs
Runnable PoC: src/test/2023-04/Sentiment_exp.sol
