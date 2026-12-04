---
id: "20260915"
title: RsETHSafeModule
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/RsETHSafeModule_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
RsETHSafeModule — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
nested self-referential multicall authorization bypass drains Gnosis Safe via DELEGATECALL

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/RsETHSafeModule_exp.sol
