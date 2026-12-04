---
id: "20250221"
title: StepHeroNFTs — Reentrancy On Sell NFT
class: reentrancy
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/StepHeroNFTs_exp.sol
chains: [bsc]
loss_usd: 137900000000
---

## Invariant broken
StepHeroNFTs — Reentrancy On Sell NFT — an attacker extracted value the protocol's accounting assumed was safe
(~$137.9 BNB lost).

## Mechanism
Real on-chain exploit of StepHeroNFTs on bsc. Root cause tagged 'Reentrancy On Sell NFT'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy On Sell NFT). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2025-02/StepHeroNFTs_exp.sol
