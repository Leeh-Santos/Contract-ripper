---
id: "20221000"
title: TeamFinance
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/TeamFinance_exp.sol
chains: [ethereum]
loss_usd: 15800000
---

## Invariant broken
TeamFinance — an attacker extracted value the protocol's accounting assumed was safe
(~$Multiple Tokens ~$15.8M US$ lost).

## Mechanism
Real on-chain exploit of TeamFinance on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/TeamFinance_/status/1585770918873542656
- https://twitter.com/peckshield/status/1585587858978623491
- https://twitter.com/solid_group_1/status/1585643249305518083
- https://twitter.com/BeosinAlert/status/1585578499125178369
- https://github.com/stakewithus/notes/blob/main/notebook/uniswap-v3/tick-and-sqrt-price-x-96.ipynb
- https://www.geogebra.org/solver?i=79210883607084793911461085816%3Dsqrt(x

## DeFiHackLabs
Runnable PoC: src/test/2022-10/TeamFinance_exp.sol
