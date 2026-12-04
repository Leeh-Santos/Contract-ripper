---
id: "20240531"
title: Liquiditytokens — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-05/Liquiditytokens_exp.sol
chains: [bsc]
loss_usd: 200000
---

## Invariant broken
Liquiditytokens — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$～200K lost).

## Mechanism
Real on-chain exploit of Liquiditytokens on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x1350cc72865420ba5d3c27234fd4665ad25c021b0a75ba03bc8340a1b1f98a45
- https://x.com/EXVULSEC/status/1796499069583724638
- https://app.blocksec.com/explorer/0x8d27f9a15b1834e5f9e55d47ec32d01e7fe54f93cfc6ea9d4e8c5fbe72756897

## DeFiHackLabs
Runnable PoC: src/test/2024-05/Liquiditytokens_exp.sol
