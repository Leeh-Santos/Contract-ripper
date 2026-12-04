---
id: "20260420"
title: ThetanutsVaultShareRounding — Vault Share Rounding Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/ThetanutsVaultShareRounding_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
ThetanutsVaultShareRounding — Vault Share Rounding Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$0.15 WBTC lost).

## Mechanism
Real on-chain exploit of ThetanutsVaultShareRounding on ethereum. Root cause tagged 'Vault Share Rounding Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Vault Share Rounding Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/2933

## DeFiHackLabs
Runnable PoC: src/test/2026-04/ThetanutsVaultShareRounding_exp.sol
