---
id: "20220329"
title: Ronin Network — Bridge
class: bridge-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-03/Ronin_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Ronin Network — Bridge — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Ronin Network. Root cause tagged 'Bridge'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic (DeFiHackLabs tag: Bridge). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/coinmonks/how-to-implement-gas-less-transactions-on-ethereum-9f9273d2f059

## DeFiHackLabs
Runnable PoC: src/test/2022-03/Ronin_exp.sol
