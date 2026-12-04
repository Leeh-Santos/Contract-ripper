---
id: "20260909"
title: EtherFiAtomicQueue — missing solver access control drains victim allowances
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/EtherFiAtomicQueue_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
EtherFiAtomicQueue — missing solver access control drains victim allowances — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of EtherFiAtomicQueue. Root cause tagged 'missing solver access control drains victim allowances'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: missing solver access control drains victim allowances). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/EtherFiAtomicQueue_exp.sol
