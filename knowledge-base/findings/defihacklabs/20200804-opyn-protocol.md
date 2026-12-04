---
id: "20200804"
title: Opyn Protocol — msgValue in loop
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2020-08/Opyn_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Opyn Protocol — msgValue in loop — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Opyn Protocol. Root cause tagged 'msgValue in loop'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: msgValue in loop). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/opyn/opyn-eth-put-exploit-post-mortem-1a009e3347a8

## DeFiHackLabs
Runnable PoC: src/test/2020-08/Opyn_exp.sol
