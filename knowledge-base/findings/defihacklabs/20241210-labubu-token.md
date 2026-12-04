---
id: "20241210"
title: LABUBU Token — Logic Flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-12/LABUBU_exp.sol
chains: [base, bsc]
loss_usd: 17400000000
---

## Invariant broken
LABUBU Token — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$17.4 BNB (~ $12,048) lost).

## Mechanism
Real on-chain exploit of LABUBU Token on base, bsc. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/1866481066610958431

## DeFiHackLabs
Runnable PoC: src/test/2024-12/LABUBU_exp.sol
