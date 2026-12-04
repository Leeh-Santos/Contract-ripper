---
id: "20250612"
title: AAVEBoost — Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/AAVEBoost_exp.sol
chains: [ethereum]
loss_usd: 14800
---

## Invariant broken
AAVEBoost — Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$14.8K USD lost).

## Mechanism
Real on-chain exploit of AAVEBoost on ethereum. Root cause tagged 'Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xc4ef3b5e39d862ffcb8ff591fbb587f89d9d4ab56aec70cfb15831782239c0ce
- https://x.com/CertiKAlert/status/1933011428157563188

## DeFiHackLabs
Runnable PoC: src/test/2025-06/AAVEBoost_exp.sol
