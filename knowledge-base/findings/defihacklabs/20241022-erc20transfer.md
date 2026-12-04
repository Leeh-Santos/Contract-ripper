---
id: "20241022"
title: Erc20transfer — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/Erc20transfer_exp.sol
chains: [ethereum]
loss_usd: 14773
---

## Invariant broken
Erc20transfer — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$14,773.35 lost).

## Mechanism
Real on-chain exploit of Erc20transfer on ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/d23e_AG/status/1849064161017225645

## DeFiHackLabs
Runnable PoC: src/test/2024-10/Erc20transfer_exp.sol
