---
id: "20230930"
title: FireBirdPair — Lack Slippage Protection
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-09/FireBirdPair_exp.sol
chains: [polygon]
loss_usd: 8536000000
---

## Invariant broken
FireBirdPair — Lack Slippage Protection — an attacker extracted value the protocol's accounting assumed was safe
(~$8536 MATIC (This tx exploit 3211 MATIC) lost).

## Mechanism
Real on-chain exploit of FireBirdPair on polygon. Root cause tagged 'Lack Slippage Protection'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack Slippage Protection). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2023-09/FireBirdPair_exp.sol
