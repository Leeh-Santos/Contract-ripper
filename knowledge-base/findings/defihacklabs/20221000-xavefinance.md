---
id: "20221000"
title: XaveFinance
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/XaveFinance_exp.sol
chains: [ethereum]
loss_usd: 100000000000000
---

## Invariant broken
XaveFinance — an attacker extracted value the protocol's accounting assumed was safe
(~$100,000,000,000,000 RNBW lost).

## Mechanism
Real on-chain exploit of XaveFinance on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/xave-finance/post-mortem-safenap-dao-module-bug-505958e9c716
- https://gist.github.com/andreiashu/da5909a7230ff67a8c3b4018a9717276
- https://twitter.com/BeosinAlert/status/1579040051853303808
- https://twitter.com/AnciliaInc/status/1578952542926491650

## DeFiHackLabs
Runnable PoC: src/test/2022-10/XaveFinance_exp.sol
