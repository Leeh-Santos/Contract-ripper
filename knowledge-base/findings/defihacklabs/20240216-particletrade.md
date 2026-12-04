---
id: "20240216"
title: ParticleTrade — lack of validation data
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/ParticleTrade_exp.sol
chains: [ethereum]
loss_usd: 50
---

## Invariant broken
ParticleTrade — lack of validation data — an attacker extracted value the protocol's accounting assumed was safe
(~$50 $ETH lost).

## Mechanism
Real on-chain exploit of ParticleTrade on ethereum. Root cause tagged 'lack of validation data'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: lack of validation data). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1758028270770250134

## DeFiHackLabs
Runnable PoC: src/test/2024-02/ParticleTrade_exp.sol
