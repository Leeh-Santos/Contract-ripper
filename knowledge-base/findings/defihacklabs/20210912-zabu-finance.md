---
id: "20210912"
title: ZABU Finance — Deflationary token uncompatible
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-09/ZABU_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
ZABU Finance — Deflationary token uncompatible — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of ZABU Finance. Root cause tagged 'Deflationary token uncompatible'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Deflationary token uncompatible). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://slowmist.medium.com/brief-analysis-of-zabu-finance-being-hacked-44243919ea29

## DeFiHackLabs
Runnable PoC: src/test/2021-09/ZABU_exp.sol
