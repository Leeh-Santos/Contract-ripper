---
id: "20231013"
title: WiseLending — Donate Inflation ExchangeRate && Rounding Error
class: erc4626-inflation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/WiseLending_exp.sol
chains: [ethereum]
loss_usd: 260000
---

## Invariant broken
WiseLending — Donate Inflation ExchangeRate && Rounding Error — an attacker extracted value the protocol's accounting assumed was safe
(~$260K USD$ lost).

## Mechanism
Real on-chain exploit of WiseLending on ethereum. Root cause tagged 'Donate Inflation ExchangeRate && Rounding Error'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: erc4626-inflation (DeFiHackLabs tag: Donate Inflation ExchangeRate && Rounding Error). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/bbbb/status/1712841315522638034
- https://twitter.com/BlockSecTeam/status/1712871304993689709

## DeFiHackLabs
Runnable PoC: src/test/2023-10/WiseLending_exp.sol
