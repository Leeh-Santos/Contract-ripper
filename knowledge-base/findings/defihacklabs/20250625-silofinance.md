---
id: "20250625"
title: SiloFinance — Arbitrary Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/SiloFinance_exp.sol
chains: [ethereum]
loss_usd: 500000
---

## Invariant broken
SiloFinance — Arbitrary Call — an attacker extracted value the protocol's accounting assumed was safe
(~$500,000+ USD lost).

## Mechanism
Real on-chain exploit of SiloFinance on ethereum. Root cause tagged 'Arbitrary Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1356

## DeFiHackLabs
Runnable PoC: src/test/2025-06/SiloFinance_exp.sol
