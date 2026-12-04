---
id: "20221017"
title: Uerii Token — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/Uerii_exp.sol
chains: [ethereum]
loss_usd: 25000
---

## Invariant broken
Uerii Token — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$2,5K USDC lost).

## Mechanism
Real on-chain exploit of Uerii Token on ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1581988895142526976
- https://quillaudits.medium.com/access-control-vulnerability-in-defi-quillaudits-909e7ed4582c

## DeFiHackLabs
Runnable PoC: src/test/2022-10/Uerii_exp.sol
