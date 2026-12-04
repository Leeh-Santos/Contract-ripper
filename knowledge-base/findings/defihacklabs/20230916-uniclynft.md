---
id: "20230916"
title: uniclyNFT — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-09/uniclyNFT_exp.sol
chains: [ethereum]
loss_usd: 1
---

## Invariant broken
uniclyNFT — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$1 NFT (ID: 4689) lost).

## Mechanism
Real on-chain exploit of uniclyNFT on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/DecurityHQ/status/1703096116047421863

## DeFiHackLabs
Runnable PoC: src/test/2023-09/uniclyNFT_exp.sol
