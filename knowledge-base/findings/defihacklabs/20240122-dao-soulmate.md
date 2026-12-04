---
id: "20240122"
title: DAO_SoulMate — Incorrect Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/DAO_SoulMate_exp.sol
chains: [ethereum]
loss_usd: 319000
---

## Invariant broken
DAO_SoulMate — Incorrect Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$319K lost).

## Mechanism
Real on-chain exploit of DAO_SoulMate on ethereum. Root cause tagged 'Incorrect Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Incorrect Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x1ea0a2e88efceccb2dd93e6e5cb89e5421666caeefb1e6fc41b68168373da342
- https://twitter.com/MetaSec_xyz/status/1749743245599617282

## DeFiHackLabs
Runnable PoC: src/test/2024-01/DAO_SoulMate_exp.sol
