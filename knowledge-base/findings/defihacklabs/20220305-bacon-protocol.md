---
id: "20220305"
title: Bacon Protocol — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-03/Bacon_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Bacon Protocol — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Bacon Protocol. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2022-03/Bacon_exp.sol
