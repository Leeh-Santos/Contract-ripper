---
id: "20220713"
title: SpaceGodzilla — Flashloans & Price Manipulation
class: oracle-manipulation
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-07/SpaceGodzilla_exp.sol
chains: [bsc]
loss_usd: 25378000000000
---

## Invariant broken
SpaceGodzilla — Flashloans & Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$25,378 BUSD lost).

## Mechanism
Real on-chain exploit of SpaceGodzilla on bsc. Root cause tagged 'Flashloans & Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Flashloans & Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://mobile.twitter.com/BlockSecTeam/status/1547456591900749824
- https://www.panewslab.com/zh_hk/articledetails/u25j5p3kdvu9.html*/
- https://medium.com/numen-cyber-labs/spacegodzilla-attack-event-analysis-d29a061b17e1
- https://learnblockchain.cn/article/4396
- https://learnblockchain.cn/article/4395*/

## DeFiHackLabs
Runnable PoC: src/test/2022-07/SpaceGodzilla_exp.sol
