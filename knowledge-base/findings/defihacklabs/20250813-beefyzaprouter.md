---
id: "20250813"
title: BeefyZapRouter — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/BeefyZapRouter_exp.sol
chains: [arbitrum]
loss_usd: 6584
---

## Invariant broken
BeefyZapRouter — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$6,584.95 USD lost).

## Mechanism
Real on-chain exploit of BeefyZapRouter on arbitrum. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1664

## DeFiHackLabs
Runnable PoC: src/test/2025-08/BeefyZapRouter_exp.sol
