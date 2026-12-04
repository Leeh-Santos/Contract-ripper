---
id: "20210305"
title: Paid Network — Private key compromised
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-03/PAID_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
Paid Network — Private key compromised — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Paid Network on ethereum. Root cause tagged 'Private key compromised'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Private key compromised). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://paidnetwork.medium.com/paid-network-attack-postmortem-march-7-2021-9e4c0fef0e07

## DeFiHackLabs
Runnable PoC: src/test/2021-03/PAID_exp.sol
