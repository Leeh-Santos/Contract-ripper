---
id: "20241026"
title: CompoundFork — Flashloan attack
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/CompoundFork_exploit.sol
chains: [base]
loss_usd: 1000000
---

## Invariant broken
CompoundFork — Flashloan attack — an attacker extracted value the protocol's accounting assumed was safe
(~$1M lost).

## Mechanism
Real on-chain exploit of CompoundFork on base. Root cause tagged 'Flashloan attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: Flashloan attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/base/0x6ab5b7b51f780e8c6c5ddaf65e9badb868811a95c1fd64e86435283074d3149e?line=6
- https://x.com/Phalcon_xyz/status/1849636437349527725

## DeFiHackLabs
Runnable PoC: src/test/2024-10/CompoundFork_exploit.sol
