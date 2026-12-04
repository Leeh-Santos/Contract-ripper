---
id: "20220529"
title: NOVO Protocol — Flashloan & Price Oracle Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-05/Novo_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
NOVO Protocol — Flashloan & Price Oracle Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of NOVO Protocol on bsc. Root cause tagged 'Flashloan & Price Oracle Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Flashloan & Price Oracle Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.panewslab.com/zh_hk/articledetails/f40t9xb4.html
- https://versatile.blocksecteam.com/tx/bsc/0xc346adf14e5082e6df5aeae650f3d7f606d7e08247c2b856510766b4dfcdc57f

## DeFiHackLabs
Runnable PoC: src/test/2022-05/Novo_exp.sol
