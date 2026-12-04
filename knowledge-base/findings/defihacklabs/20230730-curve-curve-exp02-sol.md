---
id: "20230730"
title: Curve — Vyper Compiler Bug && Reentrancy
class: reentrancy
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/Curve_exp02.sol
chains: [ethereum]
loss_usd: 41000000
---

## Invariant broken
Curve — Vyper Compiler Bug && Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$41M USD$ lost).

## Mechanism
Real on-chain exploit of Curve on ethereum. Root cause tagged 'Vyper Compiler Bug && Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Vyper Compiler Bug && Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://hackmd.io/@LlamaRisk/BJzSKHNjn
- https://twitter.com/vyperlang/status/1685692973051498497

## DeFiHackLabs
Runnable PoC: src/test/2023-07/Curve_exp02.sol
