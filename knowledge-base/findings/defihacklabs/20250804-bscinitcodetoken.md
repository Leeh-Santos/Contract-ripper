---
id: "20250804"
title: BscInitcodeToken — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/BscInitcodeToken_exp.sol
chains: [bsc]
loss_usd: 700
---

## Invariant broken
BscInitcodeToken — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$700.32 USD lost).

## Mechanism
Real on-chain exploit of BscInitcodeToken on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1619

## DeFiHackLabs
Runnable PoC: src/test/2025-08/BscInitcodeToken_exp.sol
