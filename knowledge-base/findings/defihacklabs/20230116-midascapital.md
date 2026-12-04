---
id: "20230116"
title: MidasCapital — Read-only Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-01/Midas_exp.sol
chains: [polygon]
loss_usd: 0
---

## Invariant broken
MidasCapital — Read-only Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of MidasCapital on polygon. Root cause tagged 'Read-only Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Read-only Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1614774855999844352
- https://twitter.com/BlockSecTeam/status/1614864084956254209

## DeFiHackLabs
Runnable PoC: src/test/2023-01/Midas_exp.sol
