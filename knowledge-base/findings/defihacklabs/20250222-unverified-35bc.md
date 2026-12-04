---
id: "20250222"
title: Unverified_35bc — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/unverified_35bc_exp.sol
chains: [bsc]
loss_usd: 6700
---

## Invariant broken
Unverified_35bc — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$6700 USD lost).

## Mechanism
Real on-chain exploit of Unverified_35bc on bsc. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xd7a61b07ca4dc5966d00b3cc99b03c6ab2cee688fa13b30bea08f5142023777d
- https://x.com/TenArmorAlert/status/1893333680417890648

## DeFiHackLabs
Runnable PoC: src/test/2025-02/unverified_35bc_exp.sol
