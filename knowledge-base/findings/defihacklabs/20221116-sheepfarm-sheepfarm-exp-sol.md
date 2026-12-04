---
id: "20221116"
title: SheepFarm — No input validation
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-11/SheepFarm_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
SheepFarm — No input validation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of SheepFarm on bsc. Root cause tagged 'No input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: No input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/AnciliaInc/status/1592658104394473472
- https://twitter.com/BlockSecTeam/status/1592734292727455744

## DeFiHackLabs
Runnable PoC: src/test/2022-11/SheepFarm_exp.sol
