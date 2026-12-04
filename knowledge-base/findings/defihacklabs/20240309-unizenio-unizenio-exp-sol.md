---
id: "20240309"
title: UnizenIO — unverified external call
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-03/UnizenIO_exp.sol
chains: [ethereum]
loss_usd: 2000000
---

## Invariant broken
UnizenIO — unverified external call — an attacker extracted value the protocol's accounting assumed was safe
(~$2M USD$ lost).

## Mechanism
Real on-chain exploit of UnizenIO on ethereum. Root cause tagged 'unverified external call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: unverified external call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x923d1d63a1165ebd3521516f6d22d015f2e1b4b22d5dc954152b6c089c765fcd
- https://twitter.com/SlowMist_Team/status/1766311510362734824

## DeFiHackLabs
Runnable PoC: src/test/2024-03/UnizenIO_exp.sol
