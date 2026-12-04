---
id: "20260831"
title: BalancerV1BPool — joinswapPoolAmountOut rounding drain across 5 pools
class: rounding-precision
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/BalancerV1BPool_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
BalancerV1BPool — joinswapPoolAmountOut rounding drain across 5 pools — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of BalancerV1BPool. Root cause tagged 'joinswapPoolAmountOut rounding drain across 5 pools'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: joinswapPoolAmountOut rounding drain across 5 pools). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/BalancerV1BPool_exp.sol
