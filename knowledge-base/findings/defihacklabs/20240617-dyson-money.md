---
id: "20240617"
title: Dyson_money — business logic flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-06/Dyson_money_exp.sol
chains: [bsc]
loss_usd: 52000000000
---

## Invariant broken
Dyson_money — business logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$52 BNB lost).

## Mechanism
Real on-chain exploit of Dyson_money on bsc. Root cause tagged 'business logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: business logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xbac614f4d103939a9611ca35f4ec9451e1e98512d573c822fbff70fafdbbb5a0

## DeFiHackLabs
Runnable PoC: src/test/2024-06/Dyson_money_exp.sol
