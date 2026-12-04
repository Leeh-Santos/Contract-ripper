---
id: "20260600"
title: AztecEscapeHatch
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/AztecEscapeHatch_exp.sol
chains: [ethereum]
loss_usd: 2200000
---

## Invariant broken
AztecEscapeHatch — an attacker extracted value the protocol's accounting assumed was safe
(~$2.2M (1158 ETH + 150,000 DAI + 0.4696 renBTC) lost).

## Mechanism
Real on-chain exploit of AztecEscapeHatch on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-06/AztecEscapeHatch_exp.sol
