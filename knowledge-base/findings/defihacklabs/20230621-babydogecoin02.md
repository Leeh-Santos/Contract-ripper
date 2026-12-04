---
id: "20230621"
title: BabyDogeCoin02 — Lack Slippage Protection
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/BabyDogeCoin02_exp.sol
chains: [bsc]
loss_usd: 100000
---

## Invariant broken
BabyDogeCoin02 — Lack Slippage Protection — an attacker extracted value the protocol's accounting assumed was safe
(~$100K USD$ lost).

## Mechanism
Real on-chain exploit of BabyDogeCoin02 on bsc. Root cause tagged 'Lack Slippage Protection'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack Slippage Protection). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/hexagate_/status/1671517819840745475

## DeFiHackLabs
Runnable PoC: src/test/2023-06/BabyDogeCoin02_exp.sol
