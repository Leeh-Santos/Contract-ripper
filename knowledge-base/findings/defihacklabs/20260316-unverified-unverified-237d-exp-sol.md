---
id: "20260316"
title: unverified — CheckoutPool Old BOC Missing Access Control
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/unverified_237d_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
unverified — CheckoutPool Old BOC Missing Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$0.28 ETH lost).

## Mechanism
Real on-chain exploit of unverified on ethereum. Root cause tagged 'CheckoutPool Old BOC Missing Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: CheckoutPool Old BOC Missing Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2034532549905580417

## DeFiHackLabs
Runnable PoC: src/test/2026-03/unverified_237d_exp.sol
