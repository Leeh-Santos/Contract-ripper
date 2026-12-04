---
id: "20260827"
title: CashCowCoin — privileged burn + premature sync() drains PancakeSwap pair
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/CashCowCoin_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
CashCowCoin — privileged burn + premature sync() drains PancakeSwap pair — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of CashCowCoin. Root cause tagged 'privileged burn + premature sync() drains PancakeSwap pair'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: privileged burn + premature sync() drains PancakeSwap pair). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/CashCowCoin_exp.sol
