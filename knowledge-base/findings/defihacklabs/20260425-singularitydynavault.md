---
id: "20260425"
title: SingularityDynaVault — Oracle Misconfiguration / Share Inflation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/SingularityDynaVault_exp.sol
chains: [base]
loss_usd: 413130
---

## Invariant broken
SingularityDynaVault — Oracle Misconfiguration / Share Inflation — an attacker extracted value the protocol's accounting assumed was safe
(~$413.13K USDC plus residual vault shares lost).

## Mechanism
Real on-chain exploit of SingularityDynaVault on base. Root cause tagged 'Oracle Misconfiguration / Share Inflation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Oracle Misconfiguration / Share Inflation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2048698708309705069

## DeFiHackLabs
Runnable PoC: src/test/2026-04/SingularityDynaVault_exp.sol
