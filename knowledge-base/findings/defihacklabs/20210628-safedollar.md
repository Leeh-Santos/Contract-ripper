---
id: "20210628"
title: SafeDollar — Deflationary token uncompatible
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-06/SafeDollar_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
SafeDollar — Deflationary token uncompatible — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of SafeDollar. Root cause tagged 'Deflationary token uncompatible'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Deflationary token uncompatible). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2021-06/SafeDollar_exp.sol
