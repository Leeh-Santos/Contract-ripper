---
id: "20231013"
title: BelugaDex — Price manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/BelugaDex_exp.sol
chains: [arbitrum]
loss_usd: 175000
---

## Invariant broken
BelugaDex — Price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$175K lost).

## Mechanism
Real on-chain exploit of BelugaDex on arbitrum. Root cause tagged 'Price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/AnciliaInc/status/1712676040471105870
- https://twitter.com/CertiKAlert/status/1712707006979613097

## DeFiHackLabs
Runnable PoC: src/test/2023-10/BelugaDex_exp.sol
