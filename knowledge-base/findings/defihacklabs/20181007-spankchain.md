---
id: "20181007"
title: SpankChain — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2018-10/SpankChain_exp.sol
chains: [ethereum]
loss_usd: 155
---

## Invariant broken
SpankChain — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$155 $ETH lost).

## Mechanism
Real on-chain exploit of SpankChain on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2018-10/SpankChain_exp.sol
