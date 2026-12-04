---
id: "20230615"
title: DEPUSDT_LEVUSDC — Incorrect access control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/DEPUSDT_LEVUSDC_exp.sol
chains: [ethereum]
loss_usd: 36000
---

## Invariant broken
DEPUSDT_LEVUSDC — Incorrect access control — an attacker extracted value the protocol's accounting assumed was safe
(~$36K USD$ (LEVUSDC) + ~69K USD$ (DEPUSDT) lost).

## Mechanism
Real on-chain exploit of DEPUSDT_LEVUSDC on ethereum. Root cause tagged 'Incorrect access control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Incorrect access control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/numencyber/status/1669278694744150016?cxt=HHwWgMDS9Z2IvKouAAAA

## DeFiHackLabs
Runnable PoC: src/test/2023-06/DEPUSDT_LEVUSDC_exp.sol
