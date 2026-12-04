---
id: "20250311"
title: DUCKVADER — Free Mint Bug
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/DUCKVADER_exp.sol
chains: [base]
loss_usd: 5
---

## Invariant broken
DUCKVADER — Free Mint Bug — an attacker extracted value the protocol's accounting assumed was safe
(~$5 ETH lost).

## Mechanism
Real on-chain exploit of DUCKVADER on base. Root cause tagged 'Free Mint Bug'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Free Mint Bug). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/1899378096056201414

## DeFiHackLabs
Runnable PoC: src/test/2025-03/DUCKVADER_exp.sol
