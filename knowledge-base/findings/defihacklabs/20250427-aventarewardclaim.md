---
id: "20250427"
title: AventaRewardClaim — Claim Accounting
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-04/AventaRewardClaim_exp.sol
chains: [ethereum]
loss_usd: 16019528
---

## Invariant broken
AventaRewardClaim — Claim Accounting — an attacker extracted value the protocol's accounting assumed was safe
(~$16,019,528 AVENTA lost).

## Mechanism
Real on-chain exploit of AventaRewardClaim on ethereum. Root cause tagged 'Claim Accounting'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Claim Accounting). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/927

## DeFiHackLabs
Runnable PoC: src/test/2025-04/AventaRewardClaim_exp.sol
