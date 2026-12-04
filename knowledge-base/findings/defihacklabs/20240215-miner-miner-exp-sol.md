---
id: "20240215"
title: Miner — lack of validation dst address
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/Miner_exp.sol
chains: [ethereum]
loss_usd: 140
---

## Invariant broken
Miner — lack of validation dst address — an attacker extracted value the protocol's accounting assumed was safe
(~$140 $ETH lost).

## Mechanism
Real on-chain exploit of Miner on ethereum. Root cause tagged 'lack of validation dst address'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: lack of validation dst address). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1757777340002681326

## DeFiHackLabs
Runnable PoC: src/test/2024-02/Miner_exp.sol
