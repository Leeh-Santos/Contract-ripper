---
id: "20230607"
title: CompounderFinance
class: oracle-manipulation
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/CompounderFinance_exp.sol
chains: [ethereum]
loss_usd: 27174000
---

## Invariant broken
CompounderFinance — an attacker extracted value the protocol's accounting assumed was safe
(~$27,174K USD$ lost).

## Mechanism
Manipulation of funds through fluctuations in the amount of exchangeable assets

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/numencyber/status/1666346419702362112

## DeFiHackLabs
Runnable PoC: src/test/2023-06/CompounderFinance_exp.sol
