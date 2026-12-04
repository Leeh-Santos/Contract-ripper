---
id: "20231031"
title: UniBotRouter — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/UniBot_exp.sol
chains: [ethereum]
loss_usd: 83994
---

## Invariant broken
UniBotRouter — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$83,994 USD$ lost).

## Mechanism
Real on-chain exploit of UniBotRouter on ethereum. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/PeckShieldAlert/status/1719251390319796477

## DeFiHackLabs
Runnable PoC: src/test/2023-10/UniBot_exp.sol
