---
id: "20250101"
title: LAURAToken — Pair Balance Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-01/LAURAToken_exp.sol
chains: [ethereum]
loss_usd: 12
---

## Invariant broken
LAURAToken — Pair Balance Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$12.340357077284305206 ETH (~$41.2K USD) lost).

## Mechanism
Real on-chain exploit of LAURAToken on ethereum. Root cause tagged 'Pair Balance Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Pair Balance Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2025-01/LAURAToken_exp.sol
