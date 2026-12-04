---
id: "20220800"
title: ReaperFarm
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/ReaperFarm_exp.sol
chains: [fantom]
loss_usd: 1700000
---

## Invariant broken
ReaperFarm — an attacker extracted value the protocol's accounting assumed was safe
(~$1.7M US$ lost).

## Mechanism
Real on-chain exploit of ReaperFarm on fantom. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Reaper_Farm/status/1554500909740302337
- https://twitter.com/BeosinAlert/status/1554476940593340421

## DeFiHackLabs
Runnable PoC: src/test/2022-08/ReaperFarm_exp.sol
