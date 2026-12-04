---
id: "20241218"
title: SlurpyCoin — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-12/SlurpyCoin_exp.sol
chains: [bsc]
loss_usd: 3000
---

## Invariant broken
SlurpyCoin — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$3k USD lost).

## Mechanism
Real on-chain exploit of SlurpyCoin on bsc. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/CertiKAlert/status/1869580379675590731

## DeFiHackLabs
Runnable PoC: src/test/2024-12/SlurpyCoin_exp.sol
