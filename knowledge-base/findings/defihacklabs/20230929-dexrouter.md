---
id: "20230929"
title: DEXRouter — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-09/DEXRouter_exp.sol
chains: [bsc]
loss_usd: 4000
---

## Invariant broken
DEXRouter — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$4K USD$ lost).

## Mechanism
Real on-chain exploit of DEXRouter on bsc. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/DecurityHQ/status/1707851321909428688

## DeFiHackLabs
Runnable PoC: src/test/2023-09/DEXRouter_exp.sol
