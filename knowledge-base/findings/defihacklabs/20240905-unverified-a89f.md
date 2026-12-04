---
id: "20240905"
title: Unverified_a89f — Access control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/unverified_a89f_exp.sol
chains: [ethereum]
loss_usd: 1500
---

## Invariant broken
Unverified_a89f — Access control — an attacker extracted value the protocol's accounting assumed was safe
(~$1.5k lost).

## Mechanism
Real on-chain exploit of Unverified_a89f on ethereum. Root cause tagged 'Access control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x83c71a83656b0fecfa860e76a9becf738930b3f1b2510c7d0339ab585090a82d
- https://app.blocksec.com/explorer/tx/eth/0xf93db4cdee0ed2af06067a9c953ebc62dd17f70be37961636c42d698cc23e932
- https://x.com/TenArmorAlert/status/1831637553415610877

## DeFiHackLabs
Runnable PoC: src/test/2024-09/unverified_a89f_exp.sol
