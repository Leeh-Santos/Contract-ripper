---
id: "20201229"
title: Cover Protocol — Incorrect calculation via cached data
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2020-12/Cover_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Cover Protocol — Incorrect calculation via cached data — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Cover Protocol. Root cause tagged 'Incorrect calculation via cached data'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect calculation via cached data). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2020-12/Cover_exp.sol
