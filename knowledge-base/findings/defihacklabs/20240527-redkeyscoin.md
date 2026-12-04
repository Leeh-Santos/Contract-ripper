---
id: "20240527"
title: RedKeysCoin — Weak RNG
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/RedKeysCoin_exp.sol
chains: [bsc]
loss_usd: 12000
---

## Invariant broken
RedKeysCoin — Weak RNG — an attacker extracted value the protocol's accounting assumed was safe
(~$12K lost).

## Mechanism
Real on-chain exploit of RedKeysCoin on bsc. Root cause tagged 'Weak RNG'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Weak RNG). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/SlowMist_Team/status/1794975336192438494

## DeFiHackLabs
Runnable PoC: src/test/2024-05/RedKeysCoin_exp.sol
