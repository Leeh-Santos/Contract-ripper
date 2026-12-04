---
id: "20241001"
title: FireToken — Pair Manipulation With Transfer Function
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/FireToken_exp.sol
chains: [ethereum]
loss_usd: 8
---

## Invariant broken
FireToken — Pair Manipulation With Transfer Function — an attacker extracted value the protocol's accounting assumed was safe
(~$8.45 ETH (~$20K USD) lost).

## Mechanism
Real on-chain exploit of FireToken on ethereum. Root cause tagged 'Pair Manipulation With Transfer Function'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Pair Manipulation With Transfer Function). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2024-10/FireToken_exp.sol
