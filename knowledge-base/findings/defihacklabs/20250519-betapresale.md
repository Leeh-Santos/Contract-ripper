---
id: "20250519"
title: BetaPresale — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/BetaPresale_exp.sol
chains: [bsc]
loss_usd: 1
---

## Invariant broken
BetaPresale — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$1.921686798824852706 WBNB and 46.474821659738262175 BUSD lost).

## Mechanism
Real on-chain exploit of BetaPresale on bsc. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1092

## DeFiHackLabs
Runnable PoC: src/test/2025-05/BetaPresale_exp.sol
