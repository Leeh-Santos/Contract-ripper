---
id: "20250408"
title: Laundromat — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-04/Laundromat_exp.sol
chains: [ethereum]
loss_usd: 1500
---

## Invariant broken
Laundromat — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$1.5K USD lost).

## Mechanism
Real on-chain exploit of Laundromat on ethereum. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x08ffb5f7ab6421720ab609b6ab0ff5622fba225ba351119c21ef92c78cb8302c
- https://x.com/TenArmorAlert/status/1909814943290884596

## DeFiHackLabs
Runnable PoC: src/test/2025-04/Laundromat_exp.sol
