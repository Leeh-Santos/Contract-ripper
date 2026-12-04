---
id: "20260526"
title: SKP Token — Owner Backdoor LP Burn + Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/SKP_exp2.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
SKP Token — Owner Backdoor LP Burn + Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of SKP Token on bsc. Root cause tagged 'Owner Backdoor LP Burn + Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Owner Backdoor LP Burn + Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.bitget.com/amp/news/detail/12560605230076

## DeFiHackLabs
Runnable PoC: src/test/2026-05/SKP_exp2.sol
