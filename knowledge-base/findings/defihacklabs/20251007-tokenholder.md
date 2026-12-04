---
id: "20251007"
title: TokenHolder — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-10/TokenHolder_exp.sol
chains: [bsc]
loss_usd: 20
---

## Invariant broken
TokenHolder — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$20 WBNB lost).

## Mechanism
Real on-chain exploit of TokenHolder on bsc. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2025-10/TokenHolder_exp.sol
