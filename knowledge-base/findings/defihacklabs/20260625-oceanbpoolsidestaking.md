---
id: "20260625"
title: OceanBPoolSideStaking
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/OceanBPoolSideStaking_exp.sol
chains: [polygon]
loss_usd: 127860
---

## Invariant broken
OceanBPoolSideStaking — an attacker extracted value the protocol's accounting assumed was safe
(~$127.86K mOCEAN lost).

## Mechanism
BPool single-sided join/exit math with SideStaking gulp accounting

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/defimonalerts/status/2070362661540286735

## DeFiHackLabs
Runnable PoC: src/test/2026-06/OceanBPoolSideStaking_exp.sol
