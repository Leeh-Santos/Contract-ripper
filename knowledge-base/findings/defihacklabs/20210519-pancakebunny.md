---
id: "20210519"
title: PancakeBunny — Price Oracle Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-05/PancakeBunny_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
PancakeBunny — Price Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of PancakeBunny on bsc. Root cause tagged 'Price Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://dashboard.tenderly.co/tx/bsc/0x9c48fd13d65f5f951882282444a45a7b84c4f673891bbdcc48af68ed305950bb/debugger?trace=0.0
- https://pancakebunny.medium.com/hello-bunny-fam-a7bf0c7a07ba
- https://cmichel.io/bsc-pancake-bunny-exploit-post-mortem/
- https://rekt.news/pancakebunny-rekt/
- https://www.newsbtc.com/news/company/bsc-flash-loan-attack-pancakebunny/

## DeFiHackLabs
Runnable PoC: src/test/2021-05/PancakeBunny_exp.sol
