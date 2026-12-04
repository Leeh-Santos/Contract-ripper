---
id: "20260515"
title: AdsharesBridge — Insufficient Validation
class: bridge-logic
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/AdsharesBridge_exp.sol
chains: [ethereum]
loss_usd: 628000
---

## Invariant broken
AdsharesBridge — Insufficient Validation — an attacker extracted value the protocol's accounting assumed was safe
(~$628K lost).

## Mechanism
Real on-chain exploit of AdsharesBridge on ethereum. Root cause tagged 'Insufficient Validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic (DeFiHackLabs tag: Insufficient Validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2055751467579936770

## DeFiHackLabs
Runnable PoC: src/test/2026-05/AdsharesBridge_exp.sol
