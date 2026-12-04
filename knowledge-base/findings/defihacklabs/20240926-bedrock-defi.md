---
id: "20240926"
title: Bedrock_DeFi — Swap ETH/BTC 1/1 in mint function
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/Bedrock_DeFi_exp.sol
chains: [ethereum]
loss_usd: 1700000
---

## Invariant broken
Bedrock_DeFi — Swap ETH/BTC 1/1 in mint function — an attacker extracted value the protocol's accounting assumed was safe
(~$1.7M US$ lost).

## Mechanism
Real on-chain exploit of Bedrock_DeFi on ethereum. Root cause tagged 'Swap ETH/BTC 1/1 in mint function'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Swap ETH/BTC 1/1 in mint function). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2024-09/Bedrock_DeFi_exp.sol
