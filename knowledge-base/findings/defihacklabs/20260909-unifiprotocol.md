---
id: "20260909"
title: UnifiProtocol
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/UnifiProtocol_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
UnifiProtocol — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
unregistered caller-supplied pool trusted for reward eligibility and math

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/UnifiProtocol_exp.sol
