---
id: "20230217"
title: Platypusdefi — Business Logic Flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-02/Platypus_exp.sol
chains: [avalanche]
loss_usd: 0
---

## Invariant broken
Platypusdefi — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Platypusdefi on avalanche. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1626367531480125440
- https://twitter.com/spreekaway/status/1626319585040338953

## DeFiHackLabs
Runnable PoC: src/test/2023-02/Platypus_exp.sol
