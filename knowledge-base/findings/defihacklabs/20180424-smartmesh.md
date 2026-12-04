---
id: "20180424"
title: SmartMesh — Overflow
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2018-04/SmartMesh_exp.sol
chains: [ethereum]
loss_usd: 140000000
---

## Invariant broken
SmartMesh — Overflow — an attacker extracted value the protocol's accounting assumed was safe
(~$140M lost).

## Mechanism
Real on-chain exploit of SmartMesh on ethereum. Root cause tagged 'Overflow'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Overflow). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://cryptojobslist.com/blog/two-vulnerable-erc20-contracts-deep-dive-beautychain-smartmesh

## DeFiHackLabs
Runnable PoC: src/test/2018-04/SmartMesh_exp.sol
