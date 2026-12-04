---
id: "20231107"
title: RBalancer — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/RBalancer_exp.sol
chains: [ethereum]
loss_usd: 17
---

## Invariant broken
RBalancer — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$17  ETH lost).

## Mechanism
Real on-chain exploit of RBalancer on ethereum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xbf5b2d22fa88965ddfc6e6d685fc7cfc683340c49e126386759ed9e4027b1415
- https://x.com/AnciliaInc/status/1722121056083943909

## DeFiHackLabs
Runnable PoC: src/test/2023-11/RBalancer_exp.sol
