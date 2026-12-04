---
id: "20260903"
title: NotionalFinance — ERC1155 fCash mint overflow drains escrow
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/NotionalFinance_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
NotionalFinance — ERC1155 fCash mint overflow drains escrow — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of NotionalFinance. Root cause tagged 'ERC1155 fCash mint overflow drains escrow'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: ERC1155 fCash mint overflow drains escrow). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/NotionalFinance_exp.sol
