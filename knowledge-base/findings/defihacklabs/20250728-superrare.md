---
id: "20250728"
title: SuperRare — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/SuperRare_exp.sol
chains: [ethereum]
loss_usd: 730000
---

## Invariant broken
SuperRare — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$730K USD lost).

## Mechanism
Real on-chain exploit of SuperRare on ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xd813751bfb98a51912b8394b5856ae4515be6a9c6e5583e06b41d9255ba6e3c1
- https://x.com/SlowMist_Team/status/1949770231733530682
- https://blog.solidityscan.com/superrare-hack-analysis-488d544d89e0

## DeFiHackLabs
Runnable PoC: src/test/2025-07/SuperRare_exp.sol
