---
id: "20221119"
title: AnnexFinance — Verify flashLoan Callback
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-11/Annex_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
AnnexFinance — Verify flashLoan Callback — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of AnnexFinance on bsc. Root cause tagged 'Verify flashLoan Callback'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: Verify flashLoan Callback). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/AnciliaInc/status/1593690338526273536

## DeFiHackLabs
Runnable PoC: src/test/2022-11/Annex_exp.sol
