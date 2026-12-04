---
id: "20240215"
title: Babyloogn — lack of validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/Babyloogn_exp.sol
chains: [bsc]
loss_usd: 2
---

## Invariant broken
Babyloogn — lack of validation — an attacker extracted value the protocol's accounting assumed was safe
(~$2.24 $WBNB lost).

## Mechanism
Real on-chain exploit of Babyloogn on bsc. Root cause tagged 'lack of validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: lack of validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0xd081d6bb96326be5305a6c00dd51d1799971794941576554341738abc1ceb202

## DeFiHackLabs
Runnable PoC: src/test/2024-02/Babyloogn_exp.sol
