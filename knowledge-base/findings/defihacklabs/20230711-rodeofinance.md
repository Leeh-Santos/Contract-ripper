---
id: "20230711"
title: RodeoFinance — TWAP Oracle Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/RodeoFinance_exp.sol
chains: [arbitrum]
loss_usd: 472
---

## Invariant broken
RodeoFinance — TWAP Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$472 Ether (~$888K) lost).

## Mechanism
Real on-chain exploit of RodeoFinance on arbitrum. Root cause tagged 'TWAP Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: TWAP Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1678765773396008967
- https://twitter.com/peckshield/status/1678700465587130368
- https://medium.com/@Rodeo_Finance/rodeo-post-mortem-overview-f35635c14101

## DeFiHackLabs
Runnable PoC: src/test/2023-07/RodeoFinance_exp.sol
