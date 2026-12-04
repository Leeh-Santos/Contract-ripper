---
id: "20250705"
title: ActivePoolScrvUsd — Urgent Redemption
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/ActivePoolScrvUsdUrgentRedemption_exp.sol
chains: [ethereum]
loss_usd: 4204
---

## Invariant broken
ActivePoolScrvUsd — Urgent Redemption — an attacker extracted value the protocol's accounting assumed was safe
(~$4,204.55 USD lost).

## Mechanism
Real on-chain exploit of ActivePoolScrvUsd on ethereum. Root cause tagged 'Urgent Redemption'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Urgent Redemption). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1415

## DeFiHackLabs
Runnable PoC: src/test/2025-07/ActivePoolScrvUsdUrgentRedemption_exp.sol
