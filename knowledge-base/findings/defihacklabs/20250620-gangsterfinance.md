---
id: "20250620"
title: Gangsterfinance — Incorrect dividends
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/Gangsterfinance_exp.sol
chains: [bsc]
loss_usd: 16500
---

## Invariant broken
Gangsterfinance — Incorrect dividends — an attacker extracted value the protocol's accounting assumed was safe
(~$16.5k USD lost).

## Mechanism
Real on-chain exploit of Gangsterfinance on bsc. Root cause tagged 'Incorrect dividends'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect dividends). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2025-06/Gangsterfinance_exp.sol
