---
id: "20230500"
title: MultiChainCapital
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-05/MultiChainCapital_exp.sol
chains: [ethereum]
loss_usd: 10
---

## Invariant broken
MultiChainCapital — an attacker extracted value the protocol's accounting assumed was safe
(~$10 ETH lost).

## Mechanism
Real on-chain exploit of MultiChainCapital on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BeosinAlert/status/1655846558762692608

## DeFiHackLabs
Runnable PoC: src/test/2023-05/MultiChainCapital_exp.sol
