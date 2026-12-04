---
id: "20260423"
title: GiddyVaultV3 — Incomplete Signature Coverage
class: signature
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/giddyvaultv3_compound_auth_exp.sol
chains: [ethereum]
loss_usd: 1300000
---

## Invariant broken
GiddyVaultV3 — Incomplete Signature Coverage — an attacker extracted value the protocol's accounting assumed was safe
(~$1.3M lost).

## Mechanism
Real on-chain exploit of GiddyVaultV3 on ethereum. Root cause tagged 'Incomplete Signature Coverage'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Incomplete Signature Coverage). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2047334517535642024

## DeFiHackLabs
Runnable PoC: src/test/2026-04/giddyvaultv3_compound_auth_exp.sol
