---
id: "20260622"
title: ATM — LP Token Burn
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/ATM_exp.sol
chains: []
loss_usd: 243543
---

## Invariant broken
ATM — LP Token Burn — an attacker extracted value the protocol's accounting assumed was safe
(~$243,543 USDT (gross drained from the ATM/USDT PancakeSwap pair) lost).

## Mechanism
Real on-chain exploit of ATM. Root cause tagged 'LP Token Burn'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: LP Token Burn). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://hacked.slowmist.io/

## DeFiHackLabs
Runnable PoC: src/test/2026-06/ATM_exp.sol
