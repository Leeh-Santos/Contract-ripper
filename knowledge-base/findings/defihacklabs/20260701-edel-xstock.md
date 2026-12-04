---
id: "20260701"
title: edel-xstock — Price Oracle Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-07/edel-xstock_exp.sol
chains: [ethereum]
loss_usd: 204215
---

## Invariant broken
edel-xstock — Price Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$204,215.57 USDC lost).

## Mechanism
Real on-chain exploit of edel-xstock on ethereum. Root cause tagged 'Price Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/2072130807356129726

## DeFiHackLabs
Runnable PoC: src/test/2026-07/edel-xstock_exp.sol
