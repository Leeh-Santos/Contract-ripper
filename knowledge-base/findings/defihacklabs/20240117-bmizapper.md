---
id: "20240117"
title: BmiZapper — Arbitrary external call vulnerability
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/Bmizapper_exp.sol
chains: [ethereum]
loss_usd: 114000
---

## Invariant broken
BmiZapper — Arbitrary external call vulnerability — an attacker extracted value the protocol's accounting assumed was safe
(~$114,000 USDC lost).

## Mechanism
Real on-chain exploit of BmiZapper on ethereum. Root cause tagged 'Arbitrary external call vulnerability'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary external call vulnerability). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x97201900198d0054a2f7a914f5625591feb6a18e7fc6bb4f0c964b967a6c15f6
- https://x.com/0xmstore/status/1747756898172952725?s=20

## DeFiHackLabs
Runnable PoC: src/test/2024-01/Bmizapper_exp.sol
