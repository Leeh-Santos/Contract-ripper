---
id: "20250717"
title: unverified — Signature Verification
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/unverified_8fd3_exp.sol
chains: [bsc]
loss_usd: 502
---

## Invariant broken
unverified — Signature Verification — an attacker extracted value the protocol's accounting assumed was safe
(~$502.42 USDT lost).

## Mechanism
Real on-chain exploit of unverified on bsc. Root cause tagged 'Signature Verification'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Signature Verification). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1508

## DeFiHackLabs
Runnable PoC: src/test/2025-07/unverified_8fd3_exp.sol
