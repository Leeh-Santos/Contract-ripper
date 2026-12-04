---
id: "20240801"
title: Convergence — Incorrect input validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-08/Convergence_exp.sol
chains: [ethereum]
loss_usd: 200000
---

## Invariant broken
Convergence — Incorrect input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$200k USD lost).

## Mechanism
Real on-chain exploit of Convergence on ethereum. Root cause tagged 'Incorrect input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DecurityHQ/status/1819030089012527510

## DeFiHackLabs
Runnable PoC: src/test/2024-08/Convergence_exp.sol
