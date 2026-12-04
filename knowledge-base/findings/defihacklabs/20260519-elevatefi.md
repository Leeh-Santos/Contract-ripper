---
id: "20260519"
title: ElevateFi — Reserve Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/ElevateFi_exp.sol
chains: [polygon]
loss_usd: 16000
---

## Invariant broken
ElevateFi — Reserve Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$16,000 USD lost).

## Mechanism
Real on-chain exploit of ElevateFi on polygon. Root cause tagged 'Reserve Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Reserve Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/3040

## DeFiHackLabs
Runnable PoC: src/test/2026-05/ElevateFi_exp.sol
