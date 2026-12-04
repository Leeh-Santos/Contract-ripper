---
id: "20240101"
title: OrbitChain — Incorrect input validation
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/OrbitChain_exp.sol
chains: [ethereum]
loss_usd: 81000000
---

## Invariant broken
OrbitChain — Incorrect input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$81M lost).

## Mechanism
Real on-chain exploit of OrbitChain on ethereum. Root cause tagged 'Incorrect input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/eth/0xe0bada18fdc56dec125c31b1636490f85ba66016318060a066ed7050ff7271f9
- https://blog.solidityscan.com/orbit-chain-hack-analysis-b71c36a54a69
- https://explorer.phalcon.xyz/tx/eth/0x9d1351ca4ede8b36ca9cd9f9c46e3b08890d13d94dfd3074d9bb66bbcc2629b1
- https://bridge.orbitchain.io/

## DeFiHackLabs
Runnable PoC: src/test/2024-01/OrbitChain_exp.sol
