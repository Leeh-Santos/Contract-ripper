---
id: "20241119"
title: PolterFinance — FlashLoan Attack
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-11/PolterFinance_exploit.sol
chains: [fantom]
loss_usd: 7000000
---

## Invariant broken
PolterFinance — FlashLoan Attack — an attacker extracted value the protocol's accounting assumed was safe
(~$7M lost).

## Mechanism
Real on-chain exploit of PolterFinance on fantom. Root cause tagged 'FlashLoan Attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: FlashLoan Attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Bcpaintball26/status/1857865758551805976

## DeFiHackLabs
Runnable PoC: src/test/2024-11/PolterFinance_exploit.sol
