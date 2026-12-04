---
id: "20240923"
title: Bankroll_Network — Incorrect input validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/Bankroll_exp.sol
chains: [bsc]
loss_usd: 404
---

## Invariant broken
Bankroll_Network — Incorrect input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$404 WBNB lost).

## Mechanism
Real on-chain exploit of Bankroll_Network on bsc. Root cause tagged 'Incorrect input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/Phalcon_xyz/status/1838042368018137547

## DeFiHackLabs
Runnable PoC: src/test/2024-09/Bankroll_exp.sol
