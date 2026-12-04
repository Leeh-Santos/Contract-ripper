---
id: "20260600"
title: AztecEscapeHatch
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/AztecEscapeHatch_exp2.sol
chains: []
loss_usd: 0
---

## Invariant broken
AztecEscapeHatch — an attacker extracted value the protocol's accounting assumed was safe
(~$N/A (whitehat educational reproduction; no funds at risk) lost).

## Mechanism
Real on-chain exploit of AztecEscapeHatch. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/ivanbogatyy/status/2069159603942596830

## DeFiHackLabs
Runnable PoC: src/test/2026-06/AztecEscapeHatch_exp2.sol
