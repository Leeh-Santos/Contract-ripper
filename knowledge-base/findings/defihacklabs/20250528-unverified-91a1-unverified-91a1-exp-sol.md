---
id: "20250528"
title: Unverified_91a1 — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/unverified_91a1_exp.sol
chains: [base]
loss_usd: 551
---

## Invariant broken
Unverified_91a1 — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$551.22 USD lost).

## Mechanism
Real on-chain exploit of Unverified_91a1 on base. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1197

## DeFiHackLabs
Runnable PoC: src/test/2025-05/unverified_91a1_exp.sol
