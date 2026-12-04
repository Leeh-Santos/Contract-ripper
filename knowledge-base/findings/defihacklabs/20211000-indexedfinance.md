---
id: "20211000"
title: IndexedFinance
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-10/IndexedFinance_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
IndexedFinance — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of IndexedFinance on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://github.com/Crypto-Virus/indexed-finance-exploit-example/blob/master/contracts/IndexedAttack.sol
- https://blocksecteam.medium.com/the-analysis-of-indexed-finance-security-incident-8a62b9799836
- https://twitter.com/Mudit__Gupta/status/1448884940964188167

## DeFiHackLabs
Runnable PoC: src/test/2021-10/IndexedFinance_exp.sol
