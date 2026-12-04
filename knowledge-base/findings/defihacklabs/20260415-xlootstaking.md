---
id: "20260415"
title: XLootStaking — Duplicate xLOOT Redemption
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/XLootStaking_exp.sol
chains: [ethereum]
loss_usd: 6
---

## Invariant broken
XLootStaking — Duplicate xLOOT Redemption — an attacker extracted value the protocol's accounting assumed was safe
(~$6.21 ETH lost).

## Mechanism
Real on-chain exploit of XLootStaking on ethereum. Root cause tagged 'Duplicate xLOOT Redemption'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Duplicate xLOOT Redemption). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2044709964091187660

## DeFiHackLabs
Runnable PoC: src/test/2026-04/XLootStaking_exp.sol
