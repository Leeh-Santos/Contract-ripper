---
id: "20230711"
title: Libertify — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/Libertify_exp.sol
chains: [polygon]
loss_usd: 452000
---

## Invariant broken
Libertify — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$452K USD$ lost).

## Mechanism
Real on-chain exploit of Libertify on polygon. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1678688731908411393
- https://twitter.com/Phalcon_xyz/status/1678694679767031809

## DeFiHackLabs
Runnable PoC: src/test/2023-07/Libertify_exp.sol
