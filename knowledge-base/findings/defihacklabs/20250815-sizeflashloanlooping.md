---
id: "20250815"
title: SizeFlashLoanLooping — Arbitrary External Call
class: flashloan-logic
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/SizeFlashLoanLooping_exp.sol
chains: [ethereum]
loss_usd: 533
---

## Invariant broken
SizeFlashLoanLooping — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$533.05 USD lost).

## Mechanism
Real on-chain exploit of SizeFlashLoanLooping on ethereum. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1669

## DeFiHackLabs
Runnable PoC: src/test/2025-08/SizeFlashLoanLooping_exp.sol
