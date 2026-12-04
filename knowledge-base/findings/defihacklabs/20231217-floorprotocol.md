---
id: "20231217"
title: FloorProtocol — Business Logic Flaw
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/FloorProtocol_exp.sol
chains: [ethereum]
loss_usd: 16000000
---

## Invariant broken
FloorProtocol — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$1,6M lost).

## Mechanism
Real on-chain exploit of FloorProtocol on ethereum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/eth/0xec8f6d8e114caf8425736e0a3d5be2f93bbea6c01a50a7eeb3d61d2634927b40
- https://explorer.phalcon.xyz/tx/eth/0xfb9942a119c45adab3980639cd829e57b41449e3b82d610892da4bb921e81d9c
- https://explorer.phalcon.xyz/tx/eth/0xa329b27fbe0f7b7f92060a9e5370fdf03d60e5c4835f09d7234e5bbecf417ccf
- https://protos.com/floor-protocol-exploited-bored-apes-and-pudgy-penguins-gone/
- https://twitter.com/0xfoobar/status/1736190355257627064
- https://defimon.xyz/exploit/mainnet/0x7e5433f02f4bf07c4f2a2d341c450e07d7531428

## DeFiHackLabs
Runnable PoC: src/test/2023-12/FloorProtocol_exp.sol
