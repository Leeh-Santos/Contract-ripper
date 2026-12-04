---
id: "20221011"
title: Templedao — Insufficient access control
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/Templedao_exp.sol
chains: [ethereum]
loss_usd: 2300000
---

## Invariant broken
Templedao — Insufficient access control — an attacker extracted value the protocol's accounting assumed was safe
(~$2.3M lost).

## Mechanism
Real on-chain exploit of Templedao on ethereum. Root cause tagged 'Insufficient access control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Insufficient access control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1579843881893769222
- https://twitter.com/FrankResearcher/status/1579840347647414272
- https://twitter.com/spreekaway/status/1579836562338361345
- https://rekt.news/templedao-rekt/

## DeFiHackLabs
Runnable PoC: src/test/2022-10/Templedao_exp.sol
