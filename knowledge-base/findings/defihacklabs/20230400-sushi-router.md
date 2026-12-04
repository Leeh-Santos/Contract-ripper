---
id: "20230400"
title: Sushi_Router
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-04/Sushi_Router_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Sushi_Router — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Sushi_Router. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1644907207530774530
- https://twitter.com/SlowMist_Team/status/1644936375924584449
- https://twitter.com/AnciliaInc/status/1644925421006520320
- https://library.dedaub.com/ethereum/tx/0x04b166e7b4ab5105a8e9c85f08f6346de1c66368687215b0e0b58d6e5002bc32

## DeFiHackLabs
Runnable PoC: src/test/2023-04/Sushi_Router_exp.sol
