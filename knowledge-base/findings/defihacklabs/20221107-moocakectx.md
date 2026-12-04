---
id: "20221107"
title: MooCAKECTX — FlashLoan Attack
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-11/MooCAKECTX_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
MooCAKECTX — FlashLoan Attack — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of MooCAKECTX on bsc. Root cause tagged 'FlashLoan Attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: FlashLoan Attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BeosinAlert/status/1589501207181393920
- https://twitter.com/CertiKAlert/status/1589428153591615488

## DeFiHackLabs
Runnable PoC: src/test/2022-11/MooCAKECTX_exp.sol
