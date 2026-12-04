---
id: "20230513"
title: Bitpaidio — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-05/Bitpaidio_exp.sol
chains: [bsc]
loss_usd: 30000
---

## Invariant broken
Bitpaidio — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$30K US$ lost).

## Mechanism
Real on-chain exploit of Bitpaidio on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1657411284076478465

## DeFiHackLabs
Runnable PoC: src/test/2023-05/Bitpaidio_exp.sol
