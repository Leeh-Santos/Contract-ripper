---
id: "20230926"
title: XSDWETHpool — Reentrancy
class: reentrancy
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-09/XSDWETHpool_exp.sol
chains: [bsc]
loss_usd: 56900000000
---

## Invariant broken
XSDWETHpool — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$56.9 BNB lost).

## Mechanism
Real on-chain exploit of XSDWETHpool on bsc. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/CertiKAlert/status/1706765042916450781

## DeFiHackLabs
Runnable PoC: src/test/2023-09/XSDWETHpool_exp.sol
