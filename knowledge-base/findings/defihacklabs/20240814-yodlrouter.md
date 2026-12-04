---
id: "20240814"
title: YodlRouter — Arbitrary Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-08/YodlRouter_exp.sol
chains: [ethereum]
loss_usd: 5000
---

## Invariant broken
YodlRouter — Arbitrary Call — an attacker extracted value the protocol's accounting assumed was safe
(~$5k lost).

## Mechanism
Real on-chain exploit of YodlRouter on ethereum. Root cause tagged 'Arbitrary Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-08/YodlRouter_exp.sol
