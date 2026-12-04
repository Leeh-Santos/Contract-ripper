---
id: "20210728"
title: Levyathan Finance — (I) Lost keys and minting (II) Vulnerable emergencyWithdraw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-07/Levyathan_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
Levyathan Finance — (I) Lost keys and minting (II) Vulnerable emergencyWithdraw — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Levyathan Finance on bsc. Root cause tagged '(I) Lost keys and minting (II) Vulnerable emergencyWithdraw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: (I) Lost keys and minting (II) Vulnerable emergencyWithdraw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://levyathan-index.medium.com/post-mortem-levyathan-c3ff7f9a6f65

## DeFiHackLabs
Runnable PoC: src/test/2021-07/Levyathan_exp.sol
