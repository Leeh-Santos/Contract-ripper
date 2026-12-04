---
id: "20260420"
title: JuiceboxREVLoans — Fake terminal loan source validation bypass
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/JuiceboxREVLoans_exp.sol
chains: [ethereum]
loss_usd: 21
---

## Invariant broken
JuiceboxREVLoans — Fake terminal loan source validation bypass — an attacker extracted value the protocol's accounting assumed was safe
(~$21.77 ETH lost).

## Mechanism
Real on-chain exploit of JuiceboxREVLoans on ethereum. Root cause tagged 'Fake terminal loan source validation bypass'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Fake terminal loan source validation bypass). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2046862935650345139

## DeFiHackLabs
Runnable PoC: src/test/2026-04/JuiceboxREVLoans_exp.sol
