---
id: "20210625"
title: xWin Finance — subscription-incentive-mechanism
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-06/xWin_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
xWin Finance — subscription-incentive-mechanism — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of xWin Finance on bsc. Root cause tagged 'subscription-incentive-mechanism'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: subscription-incentive-mechanism). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://peckshield.medium.com/xwin-finance-incident-root-cause-analysis-71d0820e6bc1

## DeFiHackLabs
Runnable PoC: src/test/2021-06/xWin_exp.sol
