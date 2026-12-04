---
id: "20240913"
title: OTSeaStaking — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/OTSeaStaking_exp.sol
chains: [ethereum]
loss_usd: 26000
---

## Invariant broken
OTSeaStaking — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$26k US$ lost).

## Mechanism
Real on-chain exploit of OTSeaStaking on ethereum. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-09/OTSeaStaking_exp.sol
