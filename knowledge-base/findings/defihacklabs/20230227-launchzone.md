---
id: "20230227"
title: LaunchZone — Access Control
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-02/LaunchZone_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
LaunchZone — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of LaunchZone on bsc. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://blog.verichains.io/p/analyzing-the-lz-token-hack
- https://twitter.com/immunefi/status/1630210901360951296
- https://twitter.com/launchzoneann/status/1631538253424918528

## DeFiHackLabs
Runnable PoC: src/test/2023-02/LaunchZone_exp.sol
