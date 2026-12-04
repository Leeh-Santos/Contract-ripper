---
id: "20240514"
title: PredyFinance — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/PredyFinance_exp.sol
chains: [arbitrum]
loss_usd: 464000
---

## Invariant broken
PredyFinance — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$464K lost).

## Mechanism
Real on-chain exploit of PredyFinance on arbitrum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-05/PredyFinance_exp.sol
