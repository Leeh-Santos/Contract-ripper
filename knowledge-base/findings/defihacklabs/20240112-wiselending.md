---
id: "20240112"
title: WiseLending — Bad HealthFactor Check
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/WiseLending02_exp.sol
chains: [ethereum]
loss_usd: 464000
---

## Invariant broken
WiseLending — Bad HealthFactor Check — an attacker extracted value the protocol's accounting assumed was safe
(~$464K USD$ lost).

## Mechanism
Real on-chain exploit of WiseLending on ethereum. Root cause tagged 'Bad HealthFactor Check'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Bad HealthFactor Check). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/EXVULSEC/status/1746138811862577515
- https://twitter.com/peckshield/status/1745907642118123774

## DeFiHackLabs
Runnable PoC: src/test/2024-01/WiseLending02_exp.sol
