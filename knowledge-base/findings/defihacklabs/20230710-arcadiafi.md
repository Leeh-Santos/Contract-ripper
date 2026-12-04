---
id: "20230710"
title: ArcadiaFi — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/ArcadiaFi_exp.sol
chains: [ethereum, optimism]
loss_usd: 400000
---

## Invariant broken
ArcadiaFi — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$400K USD$ lost).

## Mechanism
Real on-chain exploit of ArcadiaFi on ethereum, optimism. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://arcadiafinance.medium.com/post-mortem-72e9d24a79b0
- https://twitter.com/Phalcon_xyz/status/1678250590709899264
- https://twitter.com/peckshield/status/1678265212770693121

## DeFiHackLabs
Runnable PoC: src/test/2023-07/ArcadiaFi_exp.sol
