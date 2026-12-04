---
id: "20230627"
title: UnverifiedContr_9ad32 — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/UN_exp.sol
chains: [bsc]
loss_usd: 26000
---

## Invariant broken
UnverifiedContr_9ad32 — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$26K USD$ lost).

## Mechanism
Real on-chain exploit of UnverifiedContr_9ad32 on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/MetaTrustAlert/status/1667041877428932608

## DeFiHackLabs
Runnable PoC: src/test/2023-06/UN_exp.sol
