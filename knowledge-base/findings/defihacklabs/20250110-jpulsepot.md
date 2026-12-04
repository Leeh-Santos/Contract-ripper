---
id: "20250110"
title: JPulsepot — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-01/JPulsepot_exp.sol
chains: [bsc]
loss_usd: 21500
---

## Invariant broken
JPulsepot — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$21.5K lost).

## Mechanism
Real on-chain exploit of JPulsepot on bsc. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/CertiKAlert/status/1877662352834793639

## DeFiHackLabs
Runnable PoC: src/test/2025-01/JPulsepot_exp.sol
