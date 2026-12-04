---
id: "20260500"
title: HumaCreditApprovalBypass
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/HumaCreditApprovalBypass_exp.sol
chains: [polygon]
loss_usd: 101390
---

## Invariant broken
HumaCreditApprovalBypass — an attacker extracted value the protocol's accounting assumed was safe
(~$101390 USDC lost).

## Mechanism
Real on-chain exploit of HumaCreditApprovalBypass on polygon. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-05/HumaCreditApprovalBypass_exp.sol
