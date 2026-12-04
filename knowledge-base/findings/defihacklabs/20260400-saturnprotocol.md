---
id: "20260400"
title: SaturnProtocol
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/SaturnProtocol_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
SaturnProtocol — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of SaturnProtocol. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://gist.github.com/sgInnora/b70ad98327649ed4ab976a122f45e485
- https://x.com/Innora_sg/status/2043979131617194043
- https://1rpc.io/eth
- https://rpc.ankr.com/eth

## DeFiHackLabs
Runnable PoC: src/test/2026-04/SaturnProtocol_exp.sol
