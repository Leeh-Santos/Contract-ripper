---
id: "20220824"
title: LuckyTiger NFT — Predicting Random Numbers
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/LuckyTiger_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
LuckyTiger NFT — Predicting Random Numbers — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of LuckyTiger NFT on ethereum. Root cause tagged 'Predicting Random Numbers'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Predicting Random Numbers). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://github.com/0xNezha/luckyHack

## DeFiHackLabs
Runnable PoC: src/test/2022-08/LuckyTiger_exp.sol
