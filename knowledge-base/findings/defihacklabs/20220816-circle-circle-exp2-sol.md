---
id: "20220816"
title: Circle — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/Circle_exp2.sol
chains: [ethereum]
loss_usd: 151600
---

## Invariant broken
Circle — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$151.6K lost).

## Mechanism
Real on-chain exploit of Circle on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xf1818f62c635e5c80ef16b7857da812c74ce330ebed46682b4d173bffe84c666?line=74

## DeFiHackLabs
Runnable PoC: src/test/2022-08/Circle_exp2.sol
