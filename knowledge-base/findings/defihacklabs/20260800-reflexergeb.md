---
id: "20260800"
title: ReflexerGEB
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/ReflexerGEB_exp.sol
chains: [ethereum]
loss_usd: 5
---

## Invariant broken
ReflexerGEB — an attacker extracted value the protocol's accounting assumed was safe
(~$5.94 ETH (~$14K) lost).

## Mechanism
Real on-chain exploit of ReflexerGEB on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/ReflexerGEB_exp.sol
