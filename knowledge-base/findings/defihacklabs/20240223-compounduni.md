---
id: "20240223"
title: CompoundUni — Oracle bad price
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/CompoundUni_exp.sol
chains: [ethereum]
loss_usd: 439537
---

## Invariant broken
CompoundUni — Oracle bad price — an attacker extracted value the protocol's accounting assumed was safe
(~$439537 US$ lost).

## Mechanism
Real on-chain exploit of CompoundUni on ethereum. Root cause tagged 'Oracle bad price'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Oracle bad price). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://debank.com/profile/0x2f99fb66ea797e7fa2d07262402ab38bd5e53b12
- https://twitter.com/0xLEVI104/status/1762092203894276481

## DeFiHackLabs
Runnable PoC: src/test/2024-02/CompoundUni_exp.sol
