---
id: "20260823"
title: TermFinance — Governance capture via thinly-wrapped Aragon voting power
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/TermFinance_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
TermFinance — Governance capture via thinly-wrapped Aragon voting power — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of TermFinance. Root cause tagged 'Governance capture via thinly-wrapped Aragon voting power'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Governance capture via thinly-wrapped Aragon voting power). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/TermFinance_exp.sol
