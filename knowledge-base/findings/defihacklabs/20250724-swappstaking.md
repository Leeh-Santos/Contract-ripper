---
id: "20250724"
title: SWAPPStaking — Incorrect Reward calculation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/SWAPPStaking_exp.sol
chains: [ethereum]
loss_usd: 32196
---

## Invariant broken
SWAPPStaking — Incorrect Reward calculation — an attacker extracted value the protocol's accounting assumed was safe
(~$32,196.28 USD lost).

## Mechanism
Real on-chain exploit of SWAPPStaking on ethereum. Root cause tagged 'Incorrect Reward calculation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect Reward calculation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xa02b159fb438c8f0fb2a8d90bc70d8b2273d06b55920b26f637cab072b7a0e3e
- https://x.com/deeberiroz/status/1947213692220710950

## DeFiHackLabs
Runnable PoC: src/test/2025-07/SWAPPStaking_exp.sol
