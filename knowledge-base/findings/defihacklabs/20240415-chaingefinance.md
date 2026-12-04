---
id: "20240415"
title: ChaingeFinance — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/ChaingeFinance_exp.sol
chains: [bsc]
loss_usd: 200000
---

## Invariant broken
ChaingeFinance — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$200K lost).

## Mechanism
Real on-chain exploit of ChaingeFinance on bsc. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/CertiKAlert/status/1779863821122691519
- https://x.com/ChainAegis/status/1780064080512143429
- https://github.com/Autosaida/DeFiHackAnalysis/blob/master/analysis/240415_ChaingeFinance.md

## DeFiHackLabs
Runnable PoC: src/test/2024-04/ChaingeFinance_exp.sol
