---
id: "20240401"
title: OpenLeverage — business logic flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/OpenLeverage2_exp.sol
chains: [bsc]
loss_usd: 234000
---

## Invariant broken
OpenLeverage — business logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$234K lost).

## Mechanism
Real on-chain exploit of OpenLeverage on bsc. Root cause tagged 'business logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: business logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xf78a85eb32a193e3ed2e708803b57ea8ea22a7f25792851e3de2d7945e6d02d5
- https://app.blocksec.com/explorer/tx/bsc/0x210071108f3e5cd24f49ef4b8bcdc11804984b0c0334e18a9a2cdb4cd5186067

## DeFiHackLabs
Runnable PoC: src/test/2024-04/OpenLeverage2_exp.sol
