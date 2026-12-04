---
id: "20221212"
title: BGLD (Deflationary token) — FlashLoan price manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-12/BGLD_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
BGLD (Deflationary token) — FlashLoan price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of BGLD (Deflationary token) on bsc. Root cause tagged 'FlashLoan price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: FlashLoan price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1602335214356660225

## DeFiHackLabs
Runnable PoC: src/test/2022-12/BGLD_exp.sol
