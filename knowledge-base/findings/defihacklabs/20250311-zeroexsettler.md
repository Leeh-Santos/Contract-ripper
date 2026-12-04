---
id: "20250311"
title: ZeroExSettler — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/ZeroExSettler_exp.sol
chains: [ethereum]
loss_usd: 3008
---

## Invariant broken
ZeroExSettler — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$3,008 USDT lost).

## Mechanism
Real on-chain exploit of ZeroExSettler on ethereum. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/599

## DeFiHackLabs
Runnable PoC: src/test/2025-03/ZeroExSettler_exp.sol
