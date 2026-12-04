---
id: "20240712"
title: DoughFina — Incorrect input validation
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-07/DoughFina_exp.sol
chains: [ethereum]
loss_usd: 1810000
---

## Invariant broken
DoughFina — Incorrect input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$1.81M USD lost).

## Mechanism
Real on-chain exploit of DoughFina on ethereum. Root cause tagged 'Incorrect input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x92cdcc732eebf47200ea56123716e337f6ef7d5ad714a2295794fdc6031ebb2e
- https://x.com/CertiKAlert/status/1811668992882307478

## DeFiHackLabs
Runnable PoC: src/test/2024-07/DoughFina_exp.sol
