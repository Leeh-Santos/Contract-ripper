---
id: "20240531"
title: MixedSwapRouter — Arbitrary Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/MixedSwapRouter_exp.sol
chains: [arbitrum]
loss_usd: 10000
---

## Invariant broken
MixedSwapRouter — Arbitrary Call — an attacker extracted value the protocol's accounting assumed was safe
(~$Lost: =>10000 USD(WINR tokens) lost).

## Mechanism
Real on-chain exploit of MixedSwapRouter on arbitrum. Root cause tagged 'Arbitrary Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/arbitrum/0xf57f041cb6d8a10e11edab50b84e49b59ff834c7d114d1e049cedd654c36194d
- https://x.com/ChainAegis/status/1796484286738227579

## DeFiHackLabs
Runnable PoC: src/test/2024-05/MixedSwapRouter_exp.sol
