---
id: "20210710"
title: Chainswap — Bridge, logic flaw
class: bridge-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-07/Chainswap_exp1.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
Chainswap — Bridge, logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Chainswap on ethereum. Root cause tagged 'Bridge, logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic (DeFiHackLabs tag: Bridge, logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2021-07/Chainswap_exp1.sol
