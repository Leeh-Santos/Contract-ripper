---
id: "20240528"
title: Tradeonorion — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/Tradeonorion_exp.sol
chains: [bsc]
loss_usd: 645000
---

## Invariant broken
Tradeonorion — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$645K lost).

## Mechanism
Real on-chain exploit of Tradeonorion on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x660837a1640dd9cc0561ab7ff6c85325edebfa17d8b11a3bb94457ba6dcae18c
- https://x.com/MetaSec_xyz/status/1796008961302258001

## DeFiHackLabs
Runnable PoC: src/test/2024-05/Tradeonorion_exp.sol
