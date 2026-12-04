---
id: "20221014"
title: EFLeverVault — Verify flashLoan Callback
class: flashloan-logic
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/EFLeverVault_exp.sol
chains: [ethereum]
loss_usd: 750
---

## Invariant broken
EFLeverVault — Verify flashLoan Callback — an attacker extracted value the protocol's accounting assumed was safe
(~$750 ETH lost).

## Mechanism
Real on-chain exploit of EFLeverVault on ethereum. Root cause tagged 'Verify flashLoan Callback'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: flashloan-logic (DeFiHackLabs tag: Verify flashLoan Callback). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Supremacy_CA/status/1581012823701786624
- https://twitter.com/MevRefund/status/1580917351217627136
- https://twitter.com/danielvf/status/1580936010556661761

## DeFiHackLabs
Runnable PoC: src/test/2022-10/EFLeverVault_exp.sol
