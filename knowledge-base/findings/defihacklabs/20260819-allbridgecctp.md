---
id: "20260819"
title: AllbridgeCCTP — Phantom deposit via unverified message attestation
class: bridge-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/AllbridgeCCTP_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
AllbridgeCCTP — Phantom deposit via unverified message attestation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of AllbridgeCCTP. Root cause tagged 'Phantom deposit via unverified message attestation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic (DeFiHackLabs tag: Phantom deposit via unverified message attestation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/AllbridgeCCTP_exp.sol
