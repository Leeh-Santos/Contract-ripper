---
id: "20240918"
title: Unverified_766a — Access control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/unverified_766a_exp.sol
chains: [bsc]
loss_usd: 100
---

## Invariant broken
Unverified_766a — Access control — an attacker extracted value the protocol's accounting assumed was safe
(~$100 USD lost).

## Mechanism
Real on-chain exploit of Unverified_766a on bsc. Root cause tagged 'Access control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x73d459ad3c926f5247a2018197d13b2a0acbc1fc46e1e54525c210a46130a56b
- https://x.com/TenArmorAlert/status/1836339028616188321

## DeFiHackLabs
Runnable PoC: src/test/2024-09/unverified_766a_exp.sol
