---
id: "20221000"
title: RabbyWallet_SwapRouter
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/RabbyWallet_SwapRouter_exp.sol
chains: []
loss_usd: 200000
---

## Invariant broken
RabbyWallet_SwapRouter — an attacker extracted value the protocol's accounting assumed was safe
(~$200,000 US$ lost).

## Mechanism
Real on-chain exploit of RabbyWallet_SwapRouter. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Rabby_io/status/1579833969566449666
- https://twitter.com/Supremacy_CA/status/1579813933669486592
- https://twitter.com/SlowMist_Team/status/1579839744128978945
- https://twitter.com/BeosinAlert/status/1579856733178331139

## DeFiHackLabs
Runnable PoC: src/test/2022-10/RabbyWallet_SwapRouter_exp.sol
