---
id: "20260501"
title: SharwaMarginTrading — Hegic collateral spot price manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/SharwaMarginTrading_exp.sol
chains: [arbitrum]
loss_usd: 32850
---

## Invariant broken
SharwaMarginTrading — Hegic collateral spot price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$32.85K USDC lost).

## Mechanism
Real on-chain exploit of SharwaMarginTrading on arbitrum. Root cause tagged 'Hegic collateral spot price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Hegic collateral spot price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/2975

## DeFiHackLabs
Runnable PoC: src/test/2026-05/SharwaMarginTrading_exp.sol
