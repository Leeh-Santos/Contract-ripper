---
id: "20250820"
title: MulticallWithXera — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/MulticallWithXera_exp.sol
chains: [bsc]
loss_usd: 17000
---

## Invariant broken
MulticallWithXera — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$17k USD lost).

## Mechanism
Real on-chain exploit of MulticallWithXera on bsc. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/1958354933247590450

## DeFiHackLabs
Runnable PoC: src/test/2025-08/MulticallWithXera_exp.sol
