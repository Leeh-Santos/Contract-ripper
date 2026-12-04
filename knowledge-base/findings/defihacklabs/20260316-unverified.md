---
id: "20260316"
title: unverified — CheckoutPool Old BOC Missing Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/unverified_1304_exp.sol
chains: [polygon]
loss_usd: 85730
---

## Invariant broken
unverified — CheckoutPool Old BOC Missing Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$85,730 USDC lost).

## Mechanism
Real on-chain exploit of unverified on polygon. Root cause tagged 'CheckoutPool Old BOC Missing Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: CheckoutPool Old BOC Missing Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2034532547191820390

## DeFiHackLabs
Runnable PoC: src/test/2026-03/unverified_1304_exp.sol
