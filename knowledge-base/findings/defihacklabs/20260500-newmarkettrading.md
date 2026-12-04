---
id: "20260500"
title: NewMarketTrading
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/NewMarketTrading_exp.sol
chains: []
loss_usd: 3980000
---

## Invariant broken
NewMarketTrading — an attacker extracted value the protocol's accounting assumed was safe
(~$3.98M USD across 88 Gnosis Safes on Ethereum / Base / Arbitrum lost).

## Mechanism
Real on-chain exploit of NewMarketTrading. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://rekt.news/newmarkettrading-rekt
- https://base.blockscout.com/address/0x1f1d37a3Bf840e35c6a860c7C2dA71Fe555123ca?tab=contract

## DeFiHackLabs
Runnable PoC: src/test/2026-05/NewMarketTrading_exp.sol
