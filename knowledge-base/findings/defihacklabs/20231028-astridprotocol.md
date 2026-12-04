---
id: "20231028"
title: AstridProtocol — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/Astrid_exp.sol
chains: [ethereum]
loss_usd: 228591
---

## Invariant broken
AstridProtocol — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$228591 USD$ lost).

## Mechanism
Real on-chain exploit of AstridProtocol on ethereum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1718454835966775325

## DeFiHackLabs
Runnable PoC: src/test/2023-10/Astrid_exp.sol
