---
id: "20220908"
title: NewFreeDAO — Flashloans Attack
class: flashloan-logic
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-09/NewFreeDAO_exp.sol
chains: []
loss_usd: 4481000000000
---

## Invariant broken
NewFreeDAO — Flashloans Attack — an attacker extracted value the protocol's accounting assumed was safe
(~$4481 BNB (~125M US$) lost).

## Mechanism
Real on-chain exploit of NewFreeDAO. Root cause tagged 'Flashloans Attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: Flashloans Attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1567710274244825088
- https://twitter.com/BeosinAlert/status/1567757251024396288
- https://twitter.com/BlockSecTeam/status/1567706201277988866
- https://twitter.com/SlowMist_Team/status/1567854876633309186
- https://mp.weixin.qq.com/s/xGQ9SIxrwOizog3XDnM5iw

## DeFiHackLabs
Runnable PoC: src/test/2022-09/NewFreeDAO_exp.sol
