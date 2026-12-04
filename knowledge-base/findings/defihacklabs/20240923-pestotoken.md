---
id: "20240923"
title: PestoToken — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/PestoToken_exp.sol
chains: [ethereum]
loss_usd: 1400
---

## Invariant broken
PestoToken — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$1.4K USD lost).

## Mechanism
Real on-chain exploit of PestoToken on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x3d5b4a0d560e8dd750239b578e2b85921b523835b644714dc239a2db70cf067c
- https://x.com/TenArmorAlert/status/1838225968009527652

## DeFiHackLabs
Runnable PoC: src/test/2024-09/PestoToken_exp.sol
