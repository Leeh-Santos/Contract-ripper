---
id: "20230617"
title: MidasCapitalXYZ — Precision Loss
class: rounding-precision
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/MidasCapitalXYZ_exp.sol
chains: [bsc]
loss_usd: 600000
---

## Invariant broken
MidasCapitalXYZ — Precision Loss — an attacker extracted value the protocol's accounting assumed was safe
(~$600K lost).

## Mechanism
Real on-chain exploit of MidasCapitalXYZ on bsc. Root cause tagged 'Precision Loss'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: Precision Loss). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x4a304ff08851106691f626045b0f55d403e3a0958363bdf82b96e8ce7209c3a6
- https://medium.com/midas-capital/midas-exploit-post-mortem-1ae266222994

## DeFiHackLabs
Runnable PoC: src/test/2023-06/MidasCapitalXYZ_exp.sol
