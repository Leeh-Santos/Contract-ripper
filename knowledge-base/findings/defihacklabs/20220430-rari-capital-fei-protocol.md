---
id: "20220430"
title: Rari Capital/Fei Protocol — Flashloan Attack + Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-04/Rari_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Rari Capital/Fei Protocol — Flashloan Attack + Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Rari Capital/Fei Protocol. Root cause tagged 'Flashloan Attack + Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Flashloan Attack + Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2022-04/Rari_exp.sol
