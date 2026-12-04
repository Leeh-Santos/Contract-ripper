---
id: "20250625"
title: ParaSwapDAIApproval — Stale Approval
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/ParaSwapDAIApproval_exp.sol
chains: [ethereum]
loss_usd: 2298
---

## Invariant broken
ParaSwapDAIApproval — Stale Approval — an attacker extracted value the protocol's accounting assumed was safe
(~$2,298.68 USD lost).

## Mechanism
Real on-chain exploit of ParaSwapDAIApproval on ethereum. Root cause tagged 'Stale Approval'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Stale Approval). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1352

## DeFiHackLabs
Runnable PoC: src/test/2025-06/ParaSwapDAIApproval_exp.sol
