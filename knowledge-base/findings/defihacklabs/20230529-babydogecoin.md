---
id: "20230529"
title: BabyDogeCoin — Lack Slippage Protection
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-05/BabyDogeCoin_exp.sol
chains: [bsc]
loss_usd: 7500000
---

## Invariant broken
BabyDogeCoin — Lack Slippage Protection — an attacker extracted value the protocol's accounting assumed was safe
(~$7.5M USD$ lost).

## Mechanism
Real on-chain exploit of BabyDogeCoin on bsc. Root cause tagged 'Lack Slippage Protection'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack Slippage Protection). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1662744426475831298

## DeFiHackLabs
Runnable PoC: src/test/2023-05/BabyDogeCoin_exp.sol
