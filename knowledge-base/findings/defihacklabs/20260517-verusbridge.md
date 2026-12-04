---
id: "20260517"
title: VerusBridge — Insufficient Validation
class: bridge-logic
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/VerusBridge_exp.sol
chains: [ethereum]
loss_usd: 11580000
---

## Invariant broken
VerusBridge — Insufficient Validation — an attacker extracted value the protocol's accounting assumed was safe
(~$11.58M lost).

## Mechanism
Real on-chain exploit of VerusBridge on ethereum. Root cause tagged 'Insufficient Validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic (DeFiHackLabs tag: Insufficient Validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/VerusCoin/status/2056829444124213652

## DeFiHackLabs
Runnable PoC: src/test/2026-05/VerusBridge_exp.sol
