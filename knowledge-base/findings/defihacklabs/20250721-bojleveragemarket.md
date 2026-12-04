---
id: "20250721"
title: BoJLeverageMarket — Liquidity Index Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/BoJLeverageMarket_exp.sol
chains: [base]
loss_usd: 7227
---

## Invariant broken
BoJLeverageMarket — Liquidity Index Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$7,227.59 USD lost).

## Mechanism
Real on-chain exploit of BoJLeverageMarket on base. Root cause tagged 'Liquidity Index Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Liquidity Index Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1521

## DeFiHackLabs
Runnable PoC: src/test/2025-07/BoJLeverageMarket_exp.sol
