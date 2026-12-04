---
id: "20261020"
title: SliceFundsModule
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/SliceFundsModule_exp.sol
chains: [base]
loss_usd: 41000
---

## Invariant broken
SliceFundsModule — an attacker extracted value the protocol's accounting assumed was safe
(~$41K (8.716935563284127414 ETH + 19,820.734002 USDC) lost).

## Mechanism
permissionless entry point (0x9d2edfac) credits each caller-supplied source's returned amount as a deposit without verifying the module's balance rose, then pays it out of pooled reserves when the flag is set

## Tell (how detection spots it)
Class: access-control. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/SliceFundsModule_exp.sol
