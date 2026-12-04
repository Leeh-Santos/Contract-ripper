---
id: "20231117"
title: ShibaToken — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/ShibaToken_exp.sol
chains: [bsc]
loss_usd: 31000
---

## Invariant broken
ShibaToken — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$31K lost).

## Mechanism
Real on-chain exploit of ShibaToken on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/bsc/0x75a26224da9faf37c2b3a4a634a096af7fec561f631a02c93e11e4a19d159477

## DeFiHackLabs
Runnable PoC: src/test/2023-11/ShibaToken_exp.sol
