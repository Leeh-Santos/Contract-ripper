---
id: "20231007"
title: StarsArena — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/StarsArena_exp.sol
chains: [avalanche]
loss_usd: 3000000
---

## Invariant broken
StarsArena — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$3M$ lost).

## Mechanism
Real on-chain exploit of StarsArena on avalanche. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1710556926986342911
- https://twitter.com/Phalcon_xyz/status/1710554341466395065
- https://twitter.com/peckshield/status/1710555944269292009

## DeFiHackLabs
Runnable PoC: src/test/2023-10/StarsArena_exp.sol
