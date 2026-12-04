---
id: "20250815"
title: SizeCredit — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/SizeCredit_exp.sol
chains: [ethereum]
loss_usd: 19700
---

## Invariant broken
SizeCredit — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$19.7k USD lost).

## Mechanism
Real on-chain exploit of SizeCredit on ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/SuplabsYi/status/1956306748073230785

## DeFiHackLabs
Runnable PoC: src/test/2025-08/SizeCredit_exp.sol
