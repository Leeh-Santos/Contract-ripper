---
id: "20250626"
title: ResupplyFi — Share price manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/ResupplyFi_exp.sol
chains: [ethereum]
loss_usd: 9600000
---

## Invariant broken
ResupplyFi — Share price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$9.6M USD lost).

## Mechanism
Real on-chain exploit of ResupplyFi on ethereum. Root cause tagged 'Share price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Share price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://mirror.xyz/0x521CB9b35514E9c8a8a929C890bf1489F63B2C84/ygJ1kh6satW9l_NDBM47V87CfaQbn2q0tWy_rtp76OI
- https://x.com/peckshield/status/1938061948647817647

## DeFiHackLabs
Runnable PoC: src/test/2025-06/ResupplyFi_exp.sol
