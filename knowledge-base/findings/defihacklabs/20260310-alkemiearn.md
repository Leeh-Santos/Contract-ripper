---
id: "20260310"
title: AlkemiEarn — Business Logic
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/AlkemiEarn_exp.sol
chains: [ethereum]
loss_usd: 43
---

## Invariant broken
AlkemiEarn — Business Logic — an attacker extracted value the protocol's accounting assumed was safe
(~$43.45 ETH lost).

## Mechanism
Real on-chain exploit of AlkemiEarn on ethereum. Root cause tagged 'Business Logic'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://skylens.certik.com/tx/eth/0xa17001eb39f867b8bed850de9107018a2d2503f95f15e4dceb7d68fff5ef6d9d?active_tab=events
- https://x.com/blockaid_/status/2031351883470676048?s=20
- https://x.com/blockaid_

## DeFiHackLabs
Runnable PoC: src/test/2026-03/AlkemiEarn_exp.sol
