---
id: "20240419"
title: HedgeyFinance — Logic Flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/HedgeyFinance_exp.sol
chains: [ethereum]
loss_usd: 48000000
---

## Invariant broken
HedgeyFinance — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$48M USD lost).

## Mechanism
Real on-chain exploit of HedgeyFinance on ethereum. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/@CUBE3AI/hedgey-finance-hack-detected-by-cube3-ai-minutes-before-exploit-1f500e7052d4
- https://twitter.com/Cube3AI/status/1781294512716820918

## DeFiHackLabs
Runnable PoC: src/test/2024-04/HedgeyFinance_exp.sol
