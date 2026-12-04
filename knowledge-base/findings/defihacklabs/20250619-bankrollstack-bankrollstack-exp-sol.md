---
id: "20250619"
title: BankrollStack — Incorrect dividends calculation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/BankrollStack_exp.sol
chains: [bsc]
loss_usd: 5000
---

## Invariant broken
BankrollStack — Incorrect dividends calculation — an attacker extracted value the protocol's accounting assumed was safe
(~$5k USD lost).

## Mechanism
Real on-chain exploit of BankrollStack on bsc. Root cause tagged 'Incorrect dividends calculation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect dividends calculation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/Phalcon_xyz/status/1943518566831296566
- https://x.com/TenArmorAlert/status/1935618109802459464

## DeFiHackLabs
Runnable PoC: src/test/2025-06/BankrollStack_exp.sol
