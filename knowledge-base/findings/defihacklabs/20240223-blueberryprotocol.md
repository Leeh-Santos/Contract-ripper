---
id: "20240223"
title: BlueberryProtocol — logic flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/BlueberryProtocol_exp.sol
chains: [ethereum]
loss_usd: 1400000
---

## Invariant broken
BlueberryProtocol — logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$1,400,000 USD lost).

## Mechanism
Real on-chain exploit of BlueberryProtocol on ethereum. Root cause tagged 'logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/blueberryFDN/status/1760865357236211964

## DeFiHackLabs
Runnable PoC: src/test/2024-02/BlueberryProtocol_exp.sol
