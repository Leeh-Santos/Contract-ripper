---
id: "20250726"
title: MulticallWithETH — arbitrary-call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/MulticallWithETH_exp.sol
chains: [bsc]
loss_usd: 10000
---

## Invariant broken
MulticallWithETH — arbitrary-call — an attacker extracted value the protocol's accounting assumed was safe
(~$10 K usdt lost).

## Mechanism
Real on-chain exploit of MulticallWithETH on bsc. Root cause tagged 'arbitrary-call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: arbitrary-call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2025-07/MulticallWithETH_exp.sol
