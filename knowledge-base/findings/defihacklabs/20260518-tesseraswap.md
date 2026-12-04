---
id: "20260518"
title: TesseraSwap — Callback Repayment Price Spread
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/TesseraSwap_exp.sol
chains: [base]
loss_usd: 20000
---

## Invariant broken
TesseraSwap — Callback Repayment Price Spread — an attacker extracted value the protocol's accounting assumed was safe
(~$20K lost).

## Mechanism
Real on-chain exploit of TesseraSwap on base. Root cause tagged 'Callback Repayment Price Spread'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Callback Repayment Price Spread). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/3038

## DeFiHackLabs
Runnable PoC: src/test/2026-05/TesseraSwap_exp.sol
