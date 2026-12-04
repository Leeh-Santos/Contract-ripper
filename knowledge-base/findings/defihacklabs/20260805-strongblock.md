---
id: "20260805"
title: StrongBlock — governance takeover of an abandoned Governor
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/StrongBlock_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
StrongBlock — governance takeover of an abandoned Governor — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of StrongBlock. Root cause tagged 'governance takeover of an abandoned Governor'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: governance takeover of an abandoned Governor). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/StrongBlock_exp.sol
