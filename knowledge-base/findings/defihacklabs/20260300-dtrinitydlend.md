---
id: "20260300"
title: dTRINITYdLEND
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/dTRINITYdLEND_exp.sol
chains: []
loss_usd: 257328
---

## Invariant broken
dTRINITYdLEND — an attacker extracted value the protocol's accounting assumed was safe
(~$257,328 US$ (dUSD) lost).

## Mechanism
Real on-chain exploit of dTRINITYdLEND. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://blog.verichains.io/p/deep-dive-into-the-dtribity-cbbtc

## DeFiHackLabs
Runnable PoC: src/test/2026-03/dTRINITYdLEND_exp.sol
