---
id: "20220322"
title: CompoundTUSDSweepTokenBypass — Insufficient validation
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-03/CompoundTusd_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
CompoundTUSDSweepTokenBypass — Insufficient validation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of CompoundTUSDSweepTokenBypass. Root cause tagged 'Insufficient validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Insufficient validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2022-03/CompoundTusd_exp.sol
