---
id: "20261001"
title: FlashLoopAdapter
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/FlashLoopAdapter_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
FlashLoopAdapter — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
a Safe module authenticates its caller by asking that caller whether the module is enabled (self-attestation) and then makes an unconstrained call to a caller-supplied router, letting a fake Safe drive the adapter into draining real Safes that enabled it

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/FlashLoopAdapter_exp.sol
