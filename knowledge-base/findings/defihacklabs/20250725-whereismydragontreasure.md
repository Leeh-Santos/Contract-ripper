---
id: "20250725"
title: WhereIsMyDragonTreasure — Fixed Reward Redemption
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/WhereIsMyDragonTreasure_exp.sol
chains: [ethereum]
loss_usd: 47461
---

## Invariant broken
WhereIsMyDragonTreasure — Fixed Reward Redemption — an attacker extracted value the protocol's accounting assumed was safe
(~$47,461.35 lost).

## Mechanism
Real on-chain exploit of WhereIsMyDragonTreasure on ethereum. Root cause tagged 'Fixed Reward Redemption'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Fixed Reward Redemption). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1537

## DeFiHackLabs
Runnable PoC: src/test/2025-07/WhereIsMyDragonTreasure_exp.sol
