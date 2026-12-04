---
id: "20231220"
title: TransitFinance — Lack of Validation Pool
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/TransitFinance_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
TransitFinance — Lack of Validation Pool — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of TransitFinance. Root cause tagged 'Lack of Validation Pool'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack of Validation Pool). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/bsc/0x93ae5f0a121d5e1aadae052c36bc5ecf2d406d35222f4c6a5d63fef1d6de1081
- https://twitter.com/Phalcon_xyz/status/1737355152779030570

## DeFiHackLabs
Runnable PoC: src/test/2023-12/TransitFinance_exp.sol
