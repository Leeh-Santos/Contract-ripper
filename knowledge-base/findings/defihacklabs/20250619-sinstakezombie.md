---
id: "20250619"
title: SinstakeZombie — Incorrect dividends calculation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/SinstakeZombie_exp.sol
chains: [bsc]
loss_usd: 705
---

## Invariant broken
SinstakeZombie — Incorrect dividends calculation — an attacker extracted value the protocol's accounting assumed was safe
(~$705.13 USD lost).

## Mechanism
Real on-chain exploit of SinstakeZombie on bsc. Root cause tagged 'Incorrect dividends calculation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect dividends calculation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1319

## DeFiHackLabs
Runnable PoC: src/test/2025-06/SinstakeZombie_exp.sol
