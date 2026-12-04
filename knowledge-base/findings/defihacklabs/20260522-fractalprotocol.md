---
id: "20260522"
title: FractalProtocol — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/FractalProtocol_exp.sol
chains: [arbitrum]
loss_usd: 13700
---

## Invariant broken
FractalProtocol — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$13.7K lost).

## Mechanism
Real on-chain exploit of FractalProtocol on arbitrum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2058619391776878967

## DeFiHackLabs
Runnable PoC: src/test/2026-05/FractalProtocol_exp.sol
