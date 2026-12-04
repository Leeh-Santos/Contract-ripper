---
id: "20231216"
title: GoodDollar — Lack of Input Validation & Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/GoodDollar_exp.sol
chains: [ethereum]
loss_usd: 2000000
---

## Invariant broken
GoodDollar — Lack of Input Validation & Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$2M (DAI + GoodDollarToken. Info from 'balance changes' in Blocksec Explorer) lost).

## Mechanism
Real on-chain exploit of GoodDollar on ethereum. Root cause tagged 'Lack of Input Validation & Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Lack of Input Validation & Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x726459a46839c915ee2fb3d8de7f986e3c7391c605b7a622112161a84c7384d0
- https://twitter.com/MetaSec_xyz/status/1736428284756607386

## DeFiHackLabs
Runnable PoC: src/test/2023-12/GoodDollar_exp.sol
