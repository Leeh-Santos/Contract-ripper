---
id: "20260302"
title: Curve LlamaLend — Share price manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/Curve_LlamaLend_exp.sol
chains: []
loss_usd: 240000
---

## Invariant broken
Curve LlamaLend — Share price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$240,000 US$ lost).

## Mechanism
Real on-chain exploit of Curve LlamaLend. Root cause tagged 'Share price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Share price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/yieldsandmore/status/2028368378457362629

## DeFiHackLabs
Runnable PoC: src/test/2026-03/Curve_LlamaLend_exp.sol
