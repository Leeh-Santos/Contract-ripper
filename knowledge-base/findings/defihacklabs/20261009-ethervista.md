---
id: "20261009"
title: EtherVista
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/EtherVista_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
EtherVista — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
EtherVistaPair.swap() multiplies its two uint112 reserves inside the K check, so on Solidity 0.5.16 the product wraps modulo 2 to the 112 and the check passes after the real reserve product has fallen. swap() accepts only factory.router(), the routerSetter had just pointed that router at the attacker's contract, and the contract paid 1 wei of VISTA for 21.365578479614736555 WETH, then after a permissionless sync swapped 4.860669107788601981 WETH of that haul for 43855.902196275763910452 VISTA

## Tell (how detection spots it)
Class: access-control. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/EtherVista_exp.sol
