---
id: "20220807"
title: EGD Finance — Flashloans & Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/EGD_Finance_exp.sol
chains: [bsc]
loss_usd: 36044
---

## Invariant broken
EGD Finance — Flashloans & Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$36,044 US$ lost).

## Mechanism
Real on-chain exploit of EGD Finance on bsc. Root cause tagged 'Flashloans & Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Flashloans & Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1556483435388350464
- https://twitter.com/PeckShieldAlert/status/1556486817406283776

## DeFiHackLabs
Runnable PoC: src/test/2022-08/EGD_Finance_exp.sol
