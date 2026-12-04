---
id: "20230623"
title: SHIDO — Business Logic
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/SHIDO_exp2.sol
chains: [bsc]
loss_usd: 977
---

## Invariant broken
SHIDO — Business Logic — an attacker extracted value the protocol's accounting assumed was safe
(~$977 WBNB lost).

## Mechanism
Real on-chain exploit of SHIDO on bsc. Root cause tagged 'Business Logic'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1672473343734480896

## DeFiHackLabs
Runnable PoC: src/test/2023-06/SHIDO_exp2.sol
