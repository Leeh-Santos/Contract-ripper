---
id: "20260831"
title: FloatProtocol — Uniswap V3 spot price manipulation of Hypervisor LP shares
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/FloatProtocol_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
FloatProtocol — Uniswap V3 spot price manipulation of Hypervisor LP shares — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of FloatProtocol. Root cause tagged 'Uniswap V3 spot price manipulation of Hypervisor LP shares'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Uniswap V3 spot price manipulation of Hypervisor LP shares). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/FloatProtocol_exp.sol
