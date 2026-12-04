---
id: "20260908"
title: OrderFactory
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/OrderFactory_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
OrderFactory — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
missing access control on createOrderForBuyer drains buyer accounts

## Tell (how detection spots it)
Class: access-control. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/OrderFactory_exp.sol
