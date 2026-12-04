---
id: "20240529"
title: MetaDragon — Lack of Access Control
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/MetaDragon_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
MetaDragon — Lack of Access Control — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of MetaDragon on bsc. Root cause tagged 'Lack of Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Lack of Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x3ad998a01ad1f1bbe6dba6a08e658c1749dabfa4a07da20ded3c73bcd6970d20
- https://x.com/Phalcon_xyz/status/1795746828064854497

## DeFiHackLabs
Runnable PoC: src/test/2024-05/MetaDragon_exp.sol
