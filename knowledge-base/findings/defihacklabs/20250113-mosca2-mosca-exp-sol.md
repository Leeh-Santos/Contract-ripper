---
id: "20250113"
title: Mosca2 — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-01/Mosca_exp.sol
chains: [bsc]
loss_usd: 19000
---

## Invariant broken
Mosca2 — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$19K lost).

## Mechanism
Real on-chain exploit of Mosca2 on bsc. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2025-01/Mosca_exp.sol
