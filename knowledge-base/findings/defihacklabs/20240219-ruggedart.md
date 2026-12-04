---
id: "20240219"
title: RuggedArt — reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/RuggedArt_exp.sol
chains: [ethereum]
loss_usd: 5
---

## Invariant broken
RuggedArt — reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$5 $ETH lost).

## Mechanism
Real on-chain exploit of RuggedArt on ethereum. Root cause tagged 'reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-02/RuggedArt_exp.sol
