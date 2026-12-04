---
id: "20230627"
title: UnverifiedContr_9ad32 — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/UnverifiedContr_9ad32_exp.sol
chains: [bsc]
loss_usd: 5955
---

## Invariant broken
UnverifiedContr_9ad32 — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$5955  USD lost).

## Mechanism
Real on-chain exploit of UnverifiedContr_9ad32 on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xe1bf84b7a57498c0573361b20b16077cc933e4c47aa0821bcea5b158a60ef505
- https://x.com/DecurityHQ/status/1673708133926031360

## DeFiHackLabs
Runnable PoC: src/test/2023-06/UnverifiedContr_9ad32_exp.sol
