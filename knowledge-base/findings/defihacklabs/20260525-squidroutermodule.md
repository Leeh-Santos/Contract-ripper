---
id: "20260525"
title: SquidRouterModule — Missing caller check
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/SquidRouterModule_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
SquidRouterModule — Missing caller check — an attacker extracted value the protocol's accounting assumed was safe
(~$0.25 WBTC + 0.29 wTAO + 0.02 WETH lost).

## Mechanism
Real on-chain exploit of SquidRouterModule on ethereum. Root cause tagged 'Missing caller check'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Missing caller check). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/3045

## DeFiHackLabs
Runnable PoC: src/test/2026-05/SquidRouterModule_exp.sol
