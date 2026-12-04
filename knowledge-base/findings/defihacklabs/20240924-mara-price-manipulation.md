---
id: "20240924"
title: MARA---price-manipulation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/MARA_exp.sol
chains: [bsc]
loss_usd: 8
---

## Invariant broken
MARA---price-manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$8.8 WBNB lost).

## Mechanism
Real on-chain exploit of MARA---price-manipulation on bsc. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-09/MARA_exp.sol
