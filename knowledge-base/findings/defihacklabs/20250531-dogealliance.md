---
id: "20250531"
title: DogeAlliance — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/DogeAlliance_exp.sol
chains: [bsc]
loss_usd: 990
---

## Invariant broken
DogeAlliance — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$990.33 USD lost).

## Mechanism
Real on-chain exploit of DogeAlliance on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1215

## DeFiHackLabs
Runnable PoC: src/test/2025-05/DogeAlliance_exp.sol
