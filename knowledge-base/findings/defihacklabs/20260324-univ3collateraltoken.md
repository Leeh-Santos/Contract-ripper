---
id: "20260324"
title: Univ3CollateralToken — Logic Error
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/Univ3CollateralToken_exp.sol
chains: [ethereum, optimism]
loss_usd: 57000
---

## Invariant broken
Univ3CollateralToken — Logic Error — an attacker extracted value the protocol's accounting assumed was safe
(~$57K USD lost).

## Mechanism
Real on-chain exploit of Univ3CollateralToken on ethereum, optimism. Root cause tagged 'Logic Error'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Error). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2036449500512891317

## DeFiHackLabs
Runnable PoC: src/test/2026-03/Univ3CollateralToken_exp.sol
