---
id: "20210125"
title: Sushi Badger Digg — Sandwich attack
class: mev-ordering
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-01/Sushi_Badger_Digg_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
Sushi Badger Digg — Sandwich attack — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Sushi Badger Digg on ethereum. Root cause tagged 'Sandwich attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: mev-ordering (DeFiHackLabs tag: Sandwich attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://cmichel.io/replaying-ethereum-hacks-sushiswap-badger-dao-digg/
- https://slowmist.medium.com/slow-mist-sushiswap-was-attacked-for-the-second-time-a47f2d110a84
- https://www.rekt.news/badgers-digg-sushi/
- https://github.com/sushiswap/sushiswap/blob/64b758156da6f9bde1d8619f142946b005c1ba4a/contracts/SushiMaker.sol#L192

## DeFiHackLabs
Runnable PoC: src/test/2021-01/Sushi_Badger_Digg_exp.sol
