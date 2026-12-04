---
id: "20260916"
title: PrimeFinance
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/PrimeFinance_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
PrimeFinance — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
permissionless stale signed oracle report overwrite drains lending pool

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://rpc.hyperliquid.xyz/evm
- https://hyperliquid.drpc.org

## DeFiHackLabs
Runnable PoC: src/test/2026-09/PrimeFinance_exp.sol
