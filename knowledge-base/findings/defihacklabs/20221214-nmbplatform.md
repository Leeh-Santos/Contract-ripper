---
id: "20221214"
title: Nmbplatform — FlashLoan price manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-12/Nmbplatform_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
Nmbplatform — FlashLoan price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Nmbplatform on bsc. Root cause tagged 'FlashLoan price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: FlashLoan price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1602877048124735489

## DeFiHackLabs
Runnable PoC: src/test/2022-12/Nmbplatform_exp.sol
