---
id: "20260921"
title: InternetToken
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/InternetToken_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
InternetToken — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
permissionless swapV3 with caller-supplied pool lets a fake callback mint INT arbitrarily

## Tell (how detection spots it)
Class: access-control. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/InternetToken_exp.sol
