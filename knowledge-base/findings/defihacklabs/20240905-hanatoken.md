---
id: "20240905"
title: HANAToken — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/HANAToken_exp.sol
chains: [ethereum]
loss_usd: 283
---

## Invariant broken
HANAToken — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$283 USD lost).

## Mechanism
Real on-chain exploit of HANAToken on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xe8cee3450545a865b4a8fffd93938ae93429574dc8e01b02bc6a02f2f4490e4e
- https://x.com/TenArmorAlert/status/1838963740731203737

## DeFiHackLabs
Runnable PoC: src/test/2024-09/HANAToken_exp.sol
