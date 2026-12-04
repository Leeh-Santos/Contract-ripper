---
id: "20231022"
title: OpenLeverage — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/OpenLeverage_exp.sol
chains: [bsc]
loss_usd: 8000
---

## Invariant broken
OpenLeverage — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$8K lost).

## Mechanism
Real on-chain exploit of OpenLeverage on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://defimon.xyz/exploit/bsc/0x5366c6ba729d9cf8d472500afc1a2976ac2fe9ff

## DeFiHackLabs
Runnable PoC: src/test/2023-10/OpenLeverage_exp.sol
