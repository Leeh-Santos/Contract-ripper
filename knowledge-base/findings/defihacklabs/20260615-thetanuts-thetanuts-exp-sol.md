---
id: "20260615"
title: Thetanuts — Index vault component-share accounting flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/Thetanuts_exp.sol
chains: [ethereum]
loss_usd: 105471
---

## Invariant broken
Thetanuts — Index vault component-share accounting flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$105471.50 USDC lost).

## Mechanism
Real on-chain exploit of Thetanuts on ethereum. Root cause tagged 'Index vault component-share accounting flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Index vault component-share accounting flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/PeckShieldAlert/status/2066540451126190312

## DeFiHackLabs
Runnable PoC: src/test/2026-06/Thetanuts_exp.sol
