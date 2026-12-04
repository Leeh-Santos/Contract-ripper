---
id: "20250716"
title: StrategyLlamaLendConvex — Share Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/StrategyLlamaLendConvex_exp.sol
chains: [ethereum]
loss_usd: 563
---

## Invariant broken
StrategyLlamaLendConvex — Share Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$563.12 USDC lost).

## Mechanism
Real on-chain exploit of StrategyLlamaLendConvex on ethereum. Root cause tagged 'Share Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Share Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1495

## DeFiHackLabs
Runnable PoC: src/test/2025-07/StrategyLlamaLendConvex_exp.sol
