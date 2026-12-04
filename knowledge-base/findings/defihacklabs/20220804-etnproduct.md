---
id: "20220804"
title: EtnProduct — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/EtnProduct_exp.sol
chains: [bsc]
loss_usd: 3074
---

## Invariant broken
EtnProduct — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$3074 USD lost).

## Mechanism
Real on-chain exploit of EtnProduct on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x72321a3b50bb68ac3b46b0ab973b0e87b6c48ab73d23c4ba2cb73527f978d995
- https://x.com/BeosinAlert/status/1555439220474642432

## DeFiHackLabs
Runnable PoC: src/test/2022-08/EtnProduct_exp.sol
