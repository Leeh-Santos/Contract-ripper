---
id: "20250717"
title: unverified — Signature Verification
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-07/unverified_54cd_exp.sol
chains: [ethereum]
loss_usd: 285700
---

## Invariant broken
unverified — Signature Verification — an attacker extracted value the protocol's accounting assumed was safe
(~$285.7K USD lost).

## Mechanism
Real on-chain exploit of unverified on ethereum. Root cause tagged 'Signature Verification'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Signature Verification). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xa57ec56af91ec70517ca71ca50101958d9c2ec9fdb61edcf35a9081c375725c2
- https://x.com/TenArmorAlert/status/1941689712621576493

## DeFiHackLabs
Runnable PoC: src/test/2025-07/unverified_54cd_exp.sol
