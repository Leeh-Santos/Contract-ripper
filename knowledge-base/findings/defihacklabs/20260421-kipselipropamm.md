---
id: "20260421"
title: KipseliPropAMM — Pricing / Decimals Mismatch
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/KipseliPropAMM_exp.sol
chains: [base]
loss_usd: 0
---

## Invariant broken
KipseliPropAMM — Pricing / Decimals Mismatch — an attacker extracted value the protocol's accounting assumed was safe
(~$0.93 cbBTC lost).

## Mechanism
Real on-chain exploit of KipseliPropAMM on base. Root cause tagged 'Pricing / Decimals Mismatch'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Pricing / Decimals Mismatch). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2046873857571934254

## DeFiHackLabs
Runnable PoC: src/test/2026-04/KipseliPropAMM_exp.sol
