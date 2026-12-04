---
id: "20220900"
title: BadGuysbyRPF
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-09/BadGuysbyRPF_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
BadGuysbyRPF — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of BadGuysbyRPF on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.youtube.com/watch?v=67vkL8XkoJ0

## DeFiHackLabs
Runnable PoC: src/test/2022-09/BadGuysbyRPF_exp.sol
