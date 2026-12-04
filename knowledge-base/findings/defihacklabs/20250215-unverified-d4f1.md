---
id: "20250215"
title: unverified_d4f1 — access-control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/unverified_d4f1_exp.sol
chains: [bsc]
loss_usd: 15200
---

## Invariant broken
unverified_d4f1 — access-control — an attacker extracted value the protocol's accounting assumed was safe
(~$15.2k USD lost).

## Mechanism
Real on-chain exploit of unverified_d4f1 on bsc. Root cause tagged 'access-control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: access-control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xc7fc7e066ec2d4ea659061b75308c9016c0efab329d1055c2a8d91cc11dc3868
- https://x.com/TenArmorAlert/status/1890776122918309932

## DeFiHackLabs
Runnable PoC: src/test/2025-02/unverified_d4f1_exp.sol
