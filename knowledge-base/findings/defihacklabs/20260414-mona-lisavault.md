---
id: "20260414"
title: MONA LisaVault — reward-farming / BurnAddress accounting exploit!
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/MONA_LisaVault_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
MONA LisaVault — reward-farming / BurnAddress accounting exploit! — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of MONA LisaVault on bsc. Root cause tagged 'reward-farming / BurnAddress accounting exploit!'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: reward-farming / BurnAddress accounting exploit!). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/phalcon/explorer/tx/bsc/0x3a60e1b3a4b0736be4f31839bfd7abc8bfc53b93ddbd3702e77fbc64561a7ea4

## DeFiHackLabs
Runnable PoC: src/test/2026-04/MONA_LisaVault_exp.sol
