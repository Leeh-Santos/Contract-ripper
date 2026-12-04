---
id: "20260907"
title: CozyFinance
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/CozyFinance_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
CozyFinance — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
unverified UMA Optimistic Oracle trigger enables unbacked protection-token redemption

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/CozyFinance_exp.sol
