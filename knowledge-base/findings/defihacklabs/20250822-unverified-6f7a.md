---
id: "20250822"
title: Unverified_6f7a — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/unverified_6f7a_exp.sol
chains: [ethereum]
loss_usd: 7630
---

## Invariant broken
Unverified_6f7a — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$7,630.46 USD lost).

## Mechanism
Real on-chain exploit of Unverified_6f7a on ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1706

## DeFiHackLabs
Runnable PoC: src/test/2025-08/unverified_6f7a_exp.sol
