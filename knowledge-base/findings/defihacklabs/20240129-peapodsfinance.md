---
id: "20240129"
title: PeapodsFinance — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/PeapodsFinance_exp.sol
chains: [ethereum]
loss_usd: 1000
---

## Invariant broken
PeapodsFinance — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$1K lost).

## Mechanism
Real on-chain exploit of PeapodsFinance on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x95c1604789c93f41940a7fd9eca11276975a9a65d250b89a247736287dbd2b7e

## DeFiHackLabs
Runnable PoC: src/test/2024-01/PeapodsFinance_exp.sol
