---
id: "20260324"
title: XocolatlLiquidator — Access Control / Input Validation
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/XocolatlLiquidator_exp.sol
chains: [base]
loss_usd: 3
---

## Invariant broken
XocolatlLiquidator — Access Control / Input Validation — an attacker extracted value the protocol's accounting assumed was safe
(~$3.25 cbETH and 0.22 WETH lost).

## Mechanism
Real on-chain exploit of XocolatlLiquidator on base. Root cause tagged 'Access Control / Input Validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control / Input Validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://base.blockscout.com/address/0xeab948ec7ce3f403b63787ba3884aaf43d07ca9c#code
- https://t.me/defimon_alerts/2834
- https://github.com/La-DAO/xocolatl-contracts/blob/10c68fb1bfd41196359bf35b8e0fb97a305898f2/contracts/AccountLiquidator.sol

## DeFiHackLabs
Runnable PoC: src/test/2026-03/XocolatlLiquidator_exp.sol
