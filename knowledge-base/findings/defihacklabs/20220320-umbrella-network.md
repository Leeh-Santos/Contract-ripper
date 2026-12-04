---
id: "20220320"
title: Umbrella Network — Underflow
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-03/Umbrella_exp.sol
chains: [bsc, ethereum]
loss_usd: 700000
---

## Invariant broken
Umbrella Network — Underflow — an attacker extracted value the protocol's accounting assumed was safe
(~$700k lost).

## Mechanism
Real on-chain exploit of Umbrella Network on bsc, ethereum. Root cause tagged 'Underflow'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Underflow). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2022-03/Umbrella_exp.sol
