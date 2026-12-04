---
id: "20210527"
title: BurgerSwap — Mathematical flaw + Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-05/BurgerSwap_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
BurgerSwap — Mathematical flaw + Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of BurgerSwap on bsc. Root cause tagged 'Mathematical flaw + Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Mathematical flaw + Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://phalcon.xyz/tx/bsc/0xac8a739c1f668b13d065d56a03c37a686e0aa1c9339e79fcbc5a2d0a6311e333
- https://lunaray.medium.com/burgerswap-attack-analysis-c0345541d69
- https://quillhashteam.medium.com/burgerswap-flash-loan-attack-analysis-888b1911daef

## DeFiHackLabs
Runnable PoC: src/test/2021-05/BurgerSwap_exp.sol
