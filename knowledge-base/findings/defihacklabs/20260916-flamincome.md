---
id: "20260916"
title: Flamincome
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/Flamincome_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Flamincome — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
permissionless Convex stakeFor inflates Strategy NAV and lets VaultYUSDT overpay on withdrawAll

## Tell (how detection spots it)
Class: access-control. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/Flamincome_exp.sol
