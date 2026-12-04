---
id: "20250812"
title: BaseBebopSettlement — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/BaseBebopSettlement_exp.sol
chains: [base]
loss_usd: 3875
---

## Invariant broken
BaseBebopSettlement — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$3,875.46 USD lost).

## Mechanism
Real on-chain exploit of BaseBebopSettlement on base. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1660

## DeFiHackLabs
Runnable PoC: src/test/2025-08/BaseBebopSettlement_exp.sol
