---
id: "20230117"
title: OmniEstate — No Input Parameter Check
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-01/OmniEstate_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
OmniEstate — No Input Parameter Check — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of OmniEstate on bsc. Root cause tagged 'No Input Parameter Check'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: No Input Parameter Check). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1615232012834705408

## DeFiHackLabs
Runnable PoC: src/test/2023-01/OmniEstate_exp.sol
