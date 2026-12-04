---
id: "20230531"
title: ERC20TokenBank — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-05/ERC20TokenBank_exp.sol
chains: [ethereum]
loss_usd: 111000
---

## Invariant broken
ERC20TokenBank — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$111K USD$ lost).

## Mechanism
Real on-chain exploit of ERC20TokenBank on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1663810037788311561

## DeFiHackLabs
Runnable PoC: src/test/2023-05/ERC20TokenBank_exp.sol
