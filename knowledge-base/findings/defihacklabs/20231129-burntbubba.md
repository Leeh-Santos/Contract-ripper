---
id: "20231129"
title: Burntbubba — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/Burntbubba_exp.sol
chains: [ethereum]
loss_usd: 3000
---

## Invariant broken
Burntbubba — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$3K lost).

## Mechanism
Real on-chain exploit of Burntbubba on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x2b6d0af0dc513a15e325703405739057f9de6ef3f99934b957653b8a3fade4c6
- https://x.com/MetaSec_xyz/status/1730044259087315046

## DeFiHackLabs
Runnable PoC: src/test/2023-11/Burntbubba_exp.sol
