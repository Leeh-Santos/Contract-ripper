---
id: "20240800"
title: OMPxContract
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-08/OMPxContract_exp.sol
chains: [ethereum]
loss_usd: 4
---

## Invariant broken
OMPxContract — an attacker extracted value the protocol's accounting assumed was safe
(~$4.37 ETH (~11527 USD) lost).

## Mechanism
Real on-chain exploit of OMPxContract on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xd927843e30c6b2bf43103d83bca6abead648eac3cad0d05b1b0eb84cd87de9b6?line=0

## DeFiHackLabs
Runnable PoC: src/test/2024-08/OMPxContract_exp.sol
