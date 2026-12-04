---
id: "20240102"
title: RadiantCapital — Loss of Precision
class: rounding-precision
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/RadiantCapital_exp.sol
chains: [arbitrum]
loss_usd: 45000000
---

## Invariant broken
RadiantCapital — Loss of Precision — an attacker extracted value the protocol's accounting assumed was safe
(~$4,5M lost).

## Mechanism
Real on-chain exploit of RadiantCapital on arbitrum. Root cause tagged 'Loss of Precision'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: Loss of Precision). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/arbitrum/0x1ce7e9a9e3b6dd3293c9067221ac3260858ce119ecb7ca860eac28b2474c7c9b
- https://neptunemutual.com/blog/how-was-radiant-capital-exploited/
- https://twitter.com/BeosinAlert/status/1742389285926678784

## DeFiHackLabs
Runnable PoC: src/test/2024-01/RadiantCapital_exp.sol
