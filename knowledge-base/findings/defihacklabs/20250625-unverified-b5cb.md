---
id: "20250625"
title: Unverified_b5cb — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/unverified_8490_exp.sol
chains: [bsc, ethereum]
loss_usd: 48300
---

## Invariant broken
Unverified_b5cb — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$48.3K USD lost).

## Mechanism
Real on-chain exploit of Unverified_b5cb on bsc, ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/1932309011564781774

## DeFiHackLabs
Runnable PoC: src/test/2025-06/unverified_8490_exp.sol
