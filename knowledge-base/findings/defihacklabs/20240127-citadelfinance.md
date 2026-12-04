---
id: "20240127"
title: CitadelFinance — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/CitadelFinance_exp.sol
chains: [arbitrum]
loss_usd: 93000
---

## Invariant broken
CitadelFinance — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$93K lost).

## Mechanism
Real on-chain exploit of CitadelFinance on arbitrum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/arbitrum/0xf52a681bc76df1e3a61d9266e3a66c7388ef579d62373feb4fd0991d36006855
- https://medium.com/neptune-mutual/how-was-citadel-finance-exploited-a5f9acd0b408
- https://app.blocksec.com/explorer/tx/arbitrum/0xcf75802229d440e4fbabb4d357fa1886c25e9a6b5c693e9e9573c71c15e2b0d3

## DeFiHackLabs
Runnable PoC: src/test/2024-01/CitadelFinance_exp.sol
