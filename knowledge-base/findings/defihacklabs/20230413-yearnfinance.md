---
id: "20230413"
title: yearnFinance — Misconfiguration
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-04/YearnFinance_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
yearnFinance — Misconfiguration — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of yearnFinance on ethereum. Root cause tagged 'Misconfiguration'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Misconfiguration). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/cmichelio/status/1646422861219807233
- https://twitter.com/BeosinAlert/status/1646481687445114881

## DeFiHackLabs
Runnable PoC: src/test/2023-04/YearnFinance_exp.sol
