---
id: "20240703"
title: UnverifiedContr_0x452E25 — lack-of-access-control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-07/UnverifiedContr_0x452E25_exp.sol
chains: [ethereum]
loss_usd: 27
---

## Invariant broken
UnverifiedContr_0x452E25 — lack-of-access-control — an attacker extracted value the protocol's accounting assumed was safe
(~$27 ETH lost).

## Mechanism
Real on-chain exploit of UnverifiedContr_0x452E25 on ethereum. Root cause tagged 'lack-of-access-control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: lack-of-access-control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/SlowMist_Team/status/1808334870650970514

## DeFiHackLabs
Runnable PoC: src/test/2024-07/UnverifiedContr_0x452E25_exp.sol
