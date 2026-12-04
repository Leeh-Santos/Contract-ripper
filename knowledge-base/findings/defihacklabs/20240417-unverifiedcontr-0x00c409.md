---
id: "20240417"
title: UnverifiedContr_0x00C409 — unverified external call
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/UnverifiedContr_0x00C409_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
UnverifiedContr_0x00C409 — unverified external call — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of UnverifiedContr_0x00C409. Root cause tagged 'unverified external call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: unverified external call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x998f1da472d927e74405b0aa1bbf5c1dbc50d74b39977bed3307ea2ada1f1d3f
- https://x.com/CyversAlerts/status/1780593407871635538

## DeFiHackLabs
Runnable PoC: src/test/2024-04/UnverifiedContr_0x00C409_exp.sol
