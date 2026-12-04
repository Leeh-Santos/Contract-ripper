---
id: "20250619"
title: BankrollNetwork — Incorrect dividends calculation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/BankrollNetwork_exp.sol
chains: [bsc]
loss_usd: 24
---

## Invariant broken
BankrollNetwork — Incorrect dividends calculation — an attacker extracted value the protocol's accounting assumed was safe
(~$24.5 WBNB lost).

## Mechanism
Real on-chain exploit of BankrollNetwork on bsc. Root cause tagged 'Incorrect dividends calculation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect dividends calculation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/Phalcon_xyz/status/1943518566831296566
- https://x.com/TenArmorAlert/status/1935618109802459464

## DeFiHackLabs
Runnable PoC: src/test/2025-06/BankrollNetwork_exp.sol
