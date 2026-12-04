---
id: "20230412"
title: MetaPoint — Unrestricted Approval
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-04/MetaPoint_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
MetaPoint — Unrestricted Approval — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of MetaPoint on bsc. Root cause tagged 'Unrestricted Approval'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Unrestricted Approval). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/PeckShieldAlert/status/1645980197987192833
- https://twitter.com/Phalcon_xyz/status/1645963327502204929

## DeFiHackLabs
Runnable PoC: src/test/2023-04/MetaPoint_exp.sol
