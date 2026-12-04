---
id: "20231122"
title: KyberSwap — precision loss
class: rounding-precision
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/KyberSwap_exp.eth.1.sol
chains: [ethereum]
loss_usd: 46000000
---

## Invariant broken
KyberSwap — precision loss — an attacker extracted value the protocol's accounting assumed was safe
(~$46M lost).

## Mechanism
Real on-chain exploit of KyberSwap on ethereum. Root cause tagged 'precision loss'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: precision loss). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x485e08dc2b6a4b3aeadcb89c3d18a37666dc7d9424961a2091d6b3696792f0f3
- https://app.blocksec.com/explorer/security-incidents
- https://twitter.com/BlockSecTeam/status/1727560157888942331
- https://blocksec.com/blog/yet-another-tragedy-of-precision-loss-an-in-depth-analysis-of-the-kyber-swap-incident-1
- https://blog.solidityscan.com/kyberswap-hack-analysis-25e25f2e4a7b
- https://slowmist.medium.com/a-deep-dive-into-the-kyberswap-hack-3e13f3305d3a

## DeFiHackLabs
Runnable PoC: src/test/2023-11/KyberSwap_exp.eth.1.sol
