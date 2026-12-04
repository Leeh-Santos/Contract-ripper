---
id: "20220810"
title: XSTABLE Protocol — Incorrect Logic Check
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/XST_exp2.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
XSTABLE Protocol — Incorrect Logic Check — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of XSTABLE Protocol on ethereum. Root cause tagged 'Incorrect Logic Check'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect Logic Check). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://tools.blocksec.com/tx/eth/0x873f7c77d5489c1990f701e9bb312c103c5ebcdcf0a472db726730814bfd55f3

## DeFiHackLabs
Runnable PoC: src/test/2022-08/XST_exp2.sol
