---
id: "20221110"
title: DFXFinance — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-11/DFX_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
DFXFinance — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of DFXFinance on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1590960299246780417
- https://twitter.com/BeosinAlert/status/1591012525914861570
- https://twitter.com/AnciliaInc/status/1590839104731684865
- https://twitter.com/peckshield/status/1590831589004816384

## DeFiHackLabs
Runnable PoC: src/test/2022-11/DFX_exp.sol
