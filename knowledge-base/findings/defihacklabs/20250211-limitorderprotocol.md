---
id: "20250211"
title: LimitOrderProtocol — Access Control
class: access-control
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/LimitOrderProtocol_exp.sol
chains: [base]
loss_usd: 2800000000000000
---

## Invariant broken
LimitOrderProtocol — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$2,800,000 BRAINS lost).

## Mechanism
Real on-chain exploit of LimitOrderProtocol on base. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/447

## DeFiHackLabs
Runnable PoC: src/test/2025-02/LimitOrderProtocol_exp.sol
