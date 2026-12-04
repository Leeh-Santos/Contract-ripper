---
id: "20170700"
title: Parity_first_hack
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2017-07/Parity_first_hack_exp.sol
chains: [ethereum]
loss_usd: 153037
---

## Invariant broken
Parity_first_hack — an attacker extracted value the protocol's accounting assumed was safe
(~$153,037 ETH (~$30M) lost).

## Mechanism
Real on-chain exploit of Parity_first_hack on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.openzeppelin.com/news/on-the-parity-wallet-multisig-hack-405a8c12e8f7
- https://haseebq.com/a-hacker-stole-31m-of-ether/

## DeFiHackLabs
Runnable PoC: src/test/2017-07/Parity_first_hack_exp.sol
