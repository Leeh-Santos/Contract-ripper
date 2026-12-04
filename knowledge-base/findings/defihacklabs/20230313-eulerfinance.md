---
id: "20230313"
title: EulerFinance — Business Logic Flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-03/Euler_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
EulerFinance — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of EulerFinance on ethereum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/FrankResearcher/status/1635241475989721089
- https://twitter.com/nomorebear/status/1635230621856600064
- https://twitter.com/peckshield/status/1635229594596036608
- https://twitter.com/BlockSecTeam/status/1635262150624305153
- https://twitter.com/SlowMist_Team/status/1635288963580825606

## DeFiHackLabs
Runnable PoC: src/test/2023-03/Euler_exp.sol
