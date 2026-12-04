---
id: "20230704"
title: BaoCommunity — Donate Inflation ExchangeRate && Rounding Error
class: erc4626-inflation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/Bao_exp.sol
chains: [ethereum]
loss_usd: 46000
---

## Invariant broken
BaoCommunity — Donate Inflation ExchangeRate && Rounding Error — an attacker extracted value the protocol's accounting assumed was safe
(~$46K USD$ lost).

## Mechanism
Real on-chain exploit of BaoCommunity on ethereum. Root cause tagged 'Donate Inflation ExchangeRate && Rounding Error'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: erc4626-inflation (DeFiHackLabs tag: Donate Inflation ExchangeRate && Rounding Error). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/PeckShieldAlert/status/1676224397248454657
- https://blog.hundred.finance/15-04-23-hundred-finance-hack-post-mortem-d895b618cf33

## DeFiHackLabs
Runnable PoC: src/test/2023-07/Bao_exp.sol
