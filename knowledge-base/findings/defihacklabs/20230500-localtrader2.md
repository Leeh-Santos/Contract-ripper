---
id: "20230500"
title: LocalTrader2
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-05/LocalTrader2_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
LocalTrader2 — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of LocalTrader2 on bsc. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/numencyber/status/1661213691893944320

## DeFiHackLabs
Runnable PoC: src/test/2023-05/LocalTrader2_exp.sol
