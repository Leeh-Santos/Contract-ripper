---
id: "20220416"
title: BeanstalkFarms — DAO + Flashloan
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-04/Beanstalk_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
BeanstalkFarms — DAO + Flashloan — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of BeanstalkFarms. Root cause tagged 'DAO + Flashloan'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: DAO + Flashloan). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://dashboard.tenderly.co/tx/mainnet/0x68cdec0ac76454c3b0f7af0b8a3895db00adf6daaf3b50a99716858c4fa54c6f

## DeFiHackLabs
Runnable PoC: src/test/2022-04/Beanstalk_exp.sol
