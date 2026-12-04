---
id: "20211027"
title: CreamFinance — Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-10/Cream_2_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
CreamFinance — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of CreamFinance on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/immunefi/hack-analysis-cream-finance-oct-2021-fc222d913fc5
- https://github.com/Hephyrius/Immuni-4-CREAM/tree/main/contracts/CREAM

## DeFiHackLabs
Runnable PoC: src/test/2021-10/Cream_2_exp.sol
