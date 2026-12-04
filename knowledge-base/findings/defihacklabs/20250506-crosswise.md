---
id: "20250506"
title: Crosswise — Trusted Forwarder Spoof
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/crosswise_exp.sol
chains: [bsc]
loss_usd: 4
---

## Invariant broken
Crosswise — Trusted Forwarder Spoof — an attacker extracted value the protocol's accounting assumed was safe
(~$4.16 WBNB lost).

## Mechanism
Real on-chain exploit of Crosswise on bsc. Root cause tagged 'Trusted Forwarder Spoof'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Trusted Forwarder Spoof). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1002

## DeFiHackLabs
Runnable PoC: src/test/2025-05/crosswise_exp.sol
