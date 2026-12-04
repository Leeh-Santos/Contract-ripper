---
id: "20221024"
title: MulticallWithoutCheck — Arbitrary External Call Vulnerability
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/MulticallWithoutCheck_exp.sol
chains: [polygon]
loss_usd: 0
---

## Invariant broken
MulticallWithoutCheck — Arbitrary External Call Vulnerability — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of MulticallWithoutCheck on polygon. Root cause tagged 'Arbitrary External Call Vulnerability'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call Vulnerability). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2022-10/MulticallWithoutCheck_exp.sol
