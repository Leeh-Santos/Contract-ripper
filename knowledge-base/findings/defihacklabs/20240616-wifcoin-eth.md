---
id: "20240616"
title: WIFCOIN_ETH — business logic flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-06/WIFCOIN_ETH_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
WIFCOIN_ETH — business logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of WIFCOIN_ETH on ethereum. Root cause tagged 'business logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: business logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/ChainAegis/status/1802550962977964139

## DeFiHackLabs
Runnable PoC: src/test/2024-06/WIFCOIN_ETH_exp.sol
