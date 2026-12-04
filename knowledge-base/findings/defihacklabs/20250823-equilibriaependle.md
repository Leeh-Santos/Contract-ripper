---
id: "20250823"
title: EquilibriaEPendle — Reward Accounting Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/EquilibriaEPendle_exp.sol
chains: [ethereum]
loss_usd: 62661
---

## Invariant broken
EquilibriaEPendle — Reward Accounting Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$62,661.57 USD lost).

## Mechanism
Real on-chain exploit of EquilibriaEPendle on ethereum. Root cause tagged 'Reward Accounting Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Reward Accounting Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1712

## DeFiHackLabs
Runnable PoC: src/test/2025-08/EquilibriaEPendle_exp.sol
