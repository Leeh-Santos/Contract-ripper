---
id: "20201121"
title: Pickle Finance — Insufficient validation
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2020-11/Pickle_exp.sol
chains: [ethereum]
loss_usd: 20000000
---

## Invariant broken
Pickle Finance — Insufficient validation — an attacker extracted value the protocol's accounting assumed was safe
(~$around 20 million DAI. lost).

## Mechanism
Real on-chain exploit of Pickle Finance on ethereum. Root cause tagged 'Insufficient validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Insufficient validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://ethtx.info/mainnet/0xe72d4e7ba9b5af0cf2a8cfb1e30fd9f388df0ab3da79790be842bfbed11087b0
- https://github.com/banteg/evil-jar/blob/master/reference/samczsun.sol

## DeFiHackLabs
Runnable PoC: src/test/2020-11/Pickle_exp.sol
