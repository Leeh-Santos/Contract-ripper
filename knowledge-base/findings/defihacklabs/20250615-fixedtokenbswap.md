---
id: "20250615"
title: FixedTokenBSwap — Price Oracle Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/FixedTokenBSwap_exp.sol
chains: [ethereum]
loss_usd: 2203
---

## Invariant broken
FixedTokenBSwap — Price Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$2,203.63 USD lost).

## Mechanism
Real on-chain exploit of FixedTokenBSwap on ethereum. Root cause tagged 'Price Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1280

## DeFiHackLabs
Runnable PoC: src/test/2025-06/FixedTokenBSwap_exp.sol
