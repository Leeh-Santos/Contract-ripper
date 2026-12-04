---
id: "20260921"
title: GaslessReservoirEnabler
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/GaslessReservoirEnabler_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
GaslessReservoirEnabler — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
erc20WithTransfersAndExecute lets a whitelisted module run unvalidated transferFrom calldata

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/GaslessReservoirEnabler_exp.sol
