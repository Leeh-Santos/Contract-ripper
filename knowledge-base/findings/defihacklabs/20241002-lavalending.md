---
id: "20241002"
title: LavaLending — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/LavaLending_exp.sol
chains: [arbitrum]
loss_usd: 1
---

## Invariant broken
LavaLending — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$1 USDC, 125795.6 cUSDC, 0,0067 WBTC, 2.25 WETH (~$130K USD) lost).

## Mechanism
Real on-chain exploit of LavaLending on arbitrum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2024-10/LavaLending_exp.sol
