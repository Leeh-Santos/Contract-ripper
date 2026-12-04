---
id: "20260615"
title: Thetanuts — Index vault component-share accounting flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/ThetanutsFi_exp.sol
chains: []
loss_usd: 2100000
---

## Invariant broken
Thetanuts — Index vault component-share accounting flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$2.1M (rescued ~$2M by whitehat) lost).

## Mechanism
Real on-chain exploit of Thetanuts. Root cause tagged 'Index vault component-share accounting flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Index vault component-share accounting flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/ThetanutsFi/status/2066569315961454925
- https://x.com/AstraSec_AI

## DeFiHackLabs
Runnable PoC: src/test/2026-06/ThetanutsFi_exp.sol
