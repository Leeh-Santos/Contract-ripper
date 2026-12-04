---
id: "20200628"
title: Balancer Protocol — Token Incompatible
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2020-06/Balancer_20200628_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
Balancer Protocol — Token Incompatible — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Balancer Protocol on ethereum. Root cause tagged 'Token Incompatible'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Token Incompatible). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2020-06/Balancer_20200628_exp.sol
