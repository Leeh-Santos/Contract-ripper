---
id: "20250223"
title: HegicOptions — Business Logic Flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/HegicOptions_exp.sol
chains: [ethereum]
loss_usd: 104000000
---

## Invariant broken
HegicOptions — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$104M lost).

## Mechanism
Real on-chain exploit of HegicOptions on ethereum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2025-02/HegicOptions_exp.sol
