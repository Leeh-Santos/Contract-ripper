---
id: "20231114"
title: OKC Project — Instant Rewards, Unlocked
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/OKC_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
OKC Project — Instant Rewards, Unlocked — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of OKC Project. Root cause tagged 'Instant Rewards, Unlocked'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Instant Rewards, Unlocked). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://lunaray.medium.com/okc-project-hack-analysis-0907312f519b
- https://dashboard.tenderly.co/tx/bnb/0xd85c603f71bb84437bc69b21d785f982f7630355573566fa365dbee4cd236f08

## DeFiHackLabs
Runnable PoC: src/test/2023-11/OKC_exp.sol
