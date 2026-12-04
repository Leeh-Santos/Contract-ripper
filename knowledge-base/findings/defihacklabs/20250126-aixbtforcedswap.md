---
id: "20250126"
title: AIXBTForcedSwap — Hardcoded Auth Key
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-01/AIXBTForcedSwap_exp.sol
chains: [base]
loss_usd: 13597
---

## Invariant broken
AIXBTForcedSwap — Hardcoded Auth Key — an attacker extracted value the protocol's accounting assumed was safe
(~$13,597.36 USDC lost).

## Mechanism
Real on-chain exploit of AIXBTForcedSwap on base. Root cause tagged 'Hardcoded Auth Key'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Hardcoded Auth Key). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/363

## DeFiHackLabs
Runnable PoC: src/test/2025-01/AIXBTForcedSwap_exp.sol
