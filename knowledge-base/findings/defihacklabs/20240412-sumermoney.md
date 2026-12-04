---
id: "20240412"
title: SumerMoney — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/SumerMoney_exp.sol
chains: [base]
loss_usd: 350000
---

## Invariant broken
SumerMoney — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$350K lost).

## Mechanism
Real on-chain exploit of SumerMoney on base. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-04/SumerMoney_exp.sol
