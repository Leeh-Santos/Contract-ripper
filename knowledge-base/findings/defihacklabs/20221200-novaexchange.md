---
id: "20221200"
title: NovaExchange
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-12/NovaExchange_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
NovaExchange — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of NovaExchange on bsc. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BeosinAlert/status/1601168659585454081

## DeFiHackLabs
Runnable PoC: src/test/2022-12/NovaExchange_exp.sol
