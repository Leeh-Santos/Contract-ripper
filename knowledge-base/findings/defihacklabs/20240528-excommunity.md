---
id: "20240528"
title: EXcommunity — Business Logic Flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/EXcommunity_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
EXcommunity — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of EXcommunity. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x5446bf2b57749abdab01813a50ce36246177f3437599f3a56bc1554f596b2c3a
- https://x.com/SlowMist_Team/status/1795648617530995130

## DeFiHackLabs
Runnable PoC: src/test/2024-05/EXcommunity_exp.sol
