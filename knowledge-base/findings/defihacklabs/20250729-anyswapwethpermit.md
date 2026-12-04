---
id: "20250729"
title: AnyswapWETHPermit — Permit Validation Bypass
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/AnyswapWETHPermit_exp.sol
chains: [ethereum]
loss_usd: 200
---

## Invariant broken
AnyswapWETHPermit — Permit Validation Bypass — an attacker extracted value the protocol's accounting assumed was safe
(~$200 WETH lost).

## Mechanism
Real on-chain exploit of AnyswapWETHPermit on ethereum. Root cause tagged 'Permit Validation Bypass'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Permit Validation Bypass). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1582

## DeFiHackLabs
Runnable PoC: src/test/2025-07/AnyswapWETHPermit_exp.sol
