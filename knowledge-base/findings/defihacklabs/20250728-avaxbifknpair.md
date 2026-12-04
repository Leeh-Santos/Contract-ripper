---
id: "20250728"
title: AvaxBIFKNPair — Flash Swap Accounting
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/AvaxBIFKNPair_exp.sol
chains: [avalanche]
loss_usd: 2422
---

## Invariant broken
AvaxBIFKNPair — Flash Swap Accounting — an attacker extracted value the protocol's accounting assumed was safe
(~$2,422.73 USD lost).

## Mechanism
Real on-chain exploit of AvaxBIFKNPair on avalanche. Root cause tagged 'Flash Swap Accounting'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Flash Swap Accounting). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/1559

## DeFiHackLabs
Runnable PoC: src/test/2025-07/AvaxBIFKNPair_exp.sol
