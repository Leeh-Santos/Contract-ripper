---
id: "20211200"
title: NerveBridge
class: bridge-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-12/NerveBridge_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
NerveBridge — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of NerveBridge on bsc. Root cause tagged 'bridge-logic'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://blocksecteam.medium.com/the-analysis-of-nerve-bridge-security-incident-ead361a21025

## DeFiHackLabs
Runnable PoC: src/test/2021-12/NerveBridge_exp.sol
