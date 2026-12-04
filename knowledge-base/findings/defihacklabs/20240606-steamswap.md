---
id: "20240606"
title: SteamSwap — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-06/SteamSwap_exp.sol
chains: [bsc]
loss_usd: 91000
---

## Invariant broken
SteamSwap — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$91k lost).

## Mechanism
Real on-chain exploit of SteamSwap on bsc. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-06/SteamSwap_exp.sol
