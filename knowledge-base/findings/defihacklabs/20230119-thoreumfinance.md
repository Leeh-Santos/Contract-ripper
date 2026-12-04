---
id: "20230119"
title: ThoreumFinance — business logic flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-01/ThoreumFinance_exp.sol
chains: [bsc]
loss_usd: 2000000000000
---

## Invariant broken
ThoreumFinance — business logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$2000 BNB (6 BNB in this tx) lost).

## Mechanism
Real on-chain exploit of ThoreumFinance on bsc. Root cause tagged 'business logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: business logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/AnciliaInc/status/1615944396134043648

## DeFiHackLabs
Runnable PoC: src/test/2023-01/ThoreumFinance_exp.sol
