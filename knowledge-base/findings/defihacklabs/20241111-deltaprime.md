---
id: "20241111"
title: DeltaPrime — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-11/DeltaPrime_exp.sol
chains: [arbitrum]
loss_usd: 4750000
---

## Invariant broken
DeltaPrime — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$4.75M lost).

## Mechanism
Real on-chain exploit of DeltaPrime on arbitrum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-11/DeltaPrime_exp.sol
