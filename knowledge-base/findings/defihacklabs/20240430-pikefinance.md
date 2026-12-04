---
id: "20240430"
title: PikeFinance — Uninitialized Proxy
class: upgradeable-proxy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/PikeFinance_exp.sol
chains: [ethereum]
loss_usd: 1400000
---

## Invariant broken
PikeFinance — Uninitialized Proxy — an attacker extracted value the protocol's accounting assumed was safe
(~$1.4M lost).

## Mechanism
Real on-chain exploit of PikeFinance on ethereum. Root cause tagged 'Uninitialized Proxy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: upgradeable-proxy (DeFiHackLabs tag: Uninitialized Proxy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2024-04/PikeFinance_exp.sol
