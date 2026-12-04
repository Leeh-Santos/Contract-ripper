---
id: "20241005"
title: AIZPTToken — Wrong Price Calculation
class: oracle-manipulation
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/AIZPTToken_exp.sol
chains: [bsc]
loss_usd: 34880000000
---

## Invariant broken
AIZPTToken — Wrong Price Calculation — an attacker extracted value the protocol's accounting assumed was safe
(~$34.88 BNB (~$20K USD) lost).

## Mechanism
Real on-chain exploit of AIZPTToken on bsc. Root cause tagged 'Wrong Price Calculation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Wrong Price Calculation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2024-10/AIZPTToken_exp.sol
