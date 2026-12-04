---
id: "20260823"
title: ArrakisGUNI — Uniswap V3 spot-price manipulation of vault mint/burn
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/ArrakisGUNI_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
ArrakisGUNI — Uniswap V3 spot-price manipulation of vault mint/burn — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of ArrakisGUNI. Root cause tagged 'Uniswap V3 spot-price manipulation of vault mint/burn'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Uniswap V3 spot-price manipulation of vault mint/burn). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/ArrakisGUNI_exp.sol
