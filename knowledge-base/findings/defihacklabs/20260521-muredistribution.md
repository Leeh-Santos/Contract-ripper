---
id: "20260521"
title: MureDistribution — Signature Verification Bypass
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/MureDistribution_exp.sol
chains: [ethereum]
loss_usd: 5
---

## Invariant broken
MureDistribution — Signature Verification Bypass — an attacker extracted value the protocol's accounting assumed was safe
(~$5.45 ETH lost).

## Mechanism
Real on-chain exploit of MureDistribution on ethereum. Root cause tagged 'Signature Verification Bypass'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Signature Verification Bypass). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2058211424761942226

## DeFiHackLabs
Runnable PoC: src/test/2026-05/MureDistribution_exp.sol
