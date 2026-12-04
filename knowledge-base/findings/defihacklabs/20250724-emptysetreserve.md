---
id: "20250724"
title: EmptySetReserve — Fixed Order Swap
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/EmptySetReserve_exp.sol
chains: [ethereum]
loss_usd: 1509
---

## Invariant broken
EmptySetReserve — Fixed Order Swap — an attacker extracted value the protocol's accounting assumed was safe
(~$1,509.78 lost).

## Mechanism
Real on-chain exploit of EmptySetReserve on ethereum. Root cause tagged 'Fixed Order Swap'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Fixed Order Swap). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1532

## DeFiHackLabs
Runnable PoC: src/test/2025-07/EmptySetReserve_exp.sol
