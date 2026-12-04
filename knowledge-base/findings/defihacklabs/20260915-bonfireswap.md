---
id: "20260915"
title: BonfireSwap
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/BonfireSwap_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
BonfireSwap — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
missing caller authorization lets anyone force-sell any approved holder's tokens

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/BonfireSwap_exp.sol
