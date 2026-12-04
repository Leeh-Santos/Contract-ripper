---
id: "20250619"
title: BankrollStack — Incorrect dividends calculation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/BankrollStackPlus_exp.sol
chains: [ethereum]
loss_usd: 12234
---

## Invariant broken
BankrollStack — Incorrect dividends calculation — an attacker extracted value the protocol's accounting assumed was safe
(~$12,234.48 USD lost).

## Mechanism
Real on-chain exploit of BankrollStack on ethereum. Root cause tagged 'Incorrect dividends calculation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect dividends calculation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1301

## DeFiHackLabs
Runnable PoC: src/test/2025-06/BankrollStackPlus_exp.sol
