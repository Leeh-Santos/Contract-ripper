---
id: "20250226"
title: HenloKart — Fake Native Deposit And Immediate Cancel
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/HenloKart_exp.sol
chains: [base]
loss_usd: 0
---

## Invariant broken
HenloKart — Fake Native Deposit And Immediate Cancel — an attacker extracted value the protocol's accounting assumed was safe
(~$0.59 ETH lost).

## Mechanism
Real on-chain exploit of HenloKart on base. Root cause tagged 'Fake Native Deposit And Immediate Cancel'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Fake Native Deposit And Immediate Cancel). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://t.me/defimon_alerts/518

## DeFiHackLabs
Runnable PoC: src/test/2025-02/HenloKart_exp.sol
