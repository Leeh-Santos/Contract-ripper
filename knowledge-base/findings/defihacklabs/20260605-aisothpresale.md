---
id: "20260605"
title: AISOTHPresale — Fixed-price presale arbitrage
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/AISOTHPresale_exp.sol
chains: [bsc]
loss_usd: 30314
---

## Invariant broken
AISOTHPresale — Fixed-price presale arbitrage — an attacker extracted value the protocol's accounting assumed was safe
(~$30,314.76 USDT lost).

## Mechanism
Real on-chain exploit of AISOTHPresale on bsc. Root cause tagged 'Fixed-price presale arbitrage'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Fixed-price presale arbitrage). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/audit_911/status/2063565495073415618

## DeFiHackLabs
Runnable PoC: src/test/2026-06/AISOTHPresale_exp.sol
