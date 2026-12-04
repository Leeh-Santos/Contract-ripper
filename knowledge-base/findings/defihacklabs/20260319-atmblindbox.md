---
id: "20260319"
title: ATMBlindBox — Weak Randomness / Predictable RNG
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/ATMBlindBox_exp.sol
chains: [bsc]
loss_usd: 13000000
---

## Invariant broken
ATMBlindBox — Weak Randomness / Predictable RNG — an attacker extracted value the protocol's accounting assumed was safe
(~$13,000,000 ATM (~99,000 USD) lost).

## Mechanism
Real on-chain exploit of ATMBlindBox on bsc. Root cause tagged 'Weak Randomness / Predictable RNG'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Weak Randomness / Predictable RNG). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/2808

## DeFiHackLabs
Runnable PoC: src/test/2026-03/ATMBlindBox_exp.sol
