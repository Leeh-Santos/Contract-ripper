---
id: "20260520"
title: MAPProtocol — Arbitrary Mint
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/MAPProtocol_exp.sol
chains: [ethereum]
loss_usd: 180000
---

## Invariant broken
MAPProtocol — Arbitrary Mint — an attacker extracted value the protocol's accounting assumed was safe
(~$180K lost).

## Mechanism
Real on-chain exploit of MAPProtocol on ethereum. Root cause tagged 'Arbitrary Mint'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary Mint). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/MapProtocol/status/2059587998409490510

## DeFiHackLabs
Runnable PoC: src/test/2026-05/MAPProtocol_exp.sol
