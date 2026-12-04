---
id: "20240514"
title: Sonne Finance — Precision loss
class: rounding-precision
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/Sonne_exp.sol
chains: [ethereum, optimism]
loss_usd: 20000000
---

## Invariant broken
Sonne Finance — Precision loss — an attacker extracted value the protocol's accounting assumed was safe
(~$20M USD$ lost).

## Mechanism
Real on-chain exploit of Sonne Finance on ethereum, optimism. Root cause tagged 'Precision loss'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: Precision loss). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-05/Sonne_exp.sol
