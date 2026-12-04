---
id: "20230905"
title: HeavensGate — Rebasing logic issue
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-09/HeavensGate_exp.sol
chains: [ethereum]
loss_usd: 8
---

## Invariant broken
HeavensGate — Rebasing logic issue — an attacker extracted value the protocol's accounting assumed was safe
(~$8ETH lost).

## Mechanism
Real on-chain exploit of HeavensGate on ethereum. Root cause tagged 'Rebasing logic issue'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Rebasing logic issue). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/hexagate_/status/1699003711937216905

## DeFiHackLabs
Runnable PoC: src/test/2023-09/HeavensGate_exp.sol
