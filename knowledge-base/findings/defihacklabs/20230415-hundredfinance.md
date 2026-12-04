---
id: "20230415"
title: HundredFinance — Donate Inflation ExchangeRate && Rounding Error
class: erc4626-inflation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-04/HundredFinance_2_exp.sol
chains: [ethereum, optimism]
loss_usd: 0
---

## Invariant broken
HundredFinance — Donate Inflation ExchangeRate && Rounding Error — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of HundredFinance on ethereum, optimism. Root cause tagged 'Donate Inflation ExchangeRate && Rounding Error'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: erc4626-inflation (DeFiHackLabs tag: Donate Inflation ExchangeRate && Rounding Error). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1647307128267476992
- https://twitter.com/danielvf/status/1647329491788677121
- https://twitter.com/hexagate_/status/1647334970258608131
- https://blog.hundred.finance/15-04-23-hundred-finance-hack-post-mortem-d895b618cf33

## DeFiHackLabs
Runnable PoC: src/test/2023-04/HundredFinance_2_exp.sol
