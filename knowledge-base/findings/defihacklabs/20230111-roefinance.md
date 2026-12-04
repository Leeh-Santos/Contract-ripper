---
id: "20230111"
title: RoeFinance — FlashLoan price manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-01/RoeFinance_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
RoeFinance — FlashLoan price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of RoeFinance on ethereum. Root cause tagged 'FlashLoan price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: FlashLoan price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1613267000913960976

## DeFiHackLabs
Runnable PoC: src/test/2023-01/RoeFinance_exp.sol
