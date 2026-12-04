---
id: "20250509"
title: Nalakuvara_LotteryTicket50 — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/Nalakuvara_LotteryTicket50_exp.sol
chains: [base]
loss_usd: 105470
---

## Invariant broken
Nalakuvara_LotteryTicket50 — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$105470 USDC lost).

## Mechanism
Real on-chain exploit of Nalakuvara_LotteryTicket50 on base. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/1921046572353417560
- https://x.com/TenArmorAlert/status/1920816516653617318

## DeFiHackLabs
Runnable PoC: src/test/2025-05/Nalakuvara_LotteryTicket50_exp.sol
