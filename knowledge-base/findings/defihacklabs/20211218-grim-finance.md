---
id: "20211218"
title: Grim Finance — Flashloan & Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-12/Grim_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Grim Finance — Flashloan & Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Grim Finance. Root cause tagged 'Flashloan & Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Flashloan & Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2021-12/Grim_exp.sol
