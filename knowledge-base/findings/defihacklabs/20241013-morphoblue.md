---
id: "20241013"
title: MorphoBlue — Overpriced Asset in Oracle
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-10/MorphoBlue_exp.sol
chains: [ethereum]
loss_usd: 230000
---

## Invariant broken
MorphoBlue — Overpriced Asset in Oracle — an attacker extracted value the protocol's accounting assumed was safe
(~$230,000 lost).

## Mechanism
Real on-chain exploit of MorphoBlue on ethereum. Root cause tagged 'Overpriced Asset in Oracle'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Overpriced Asset in Oracle). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/omeragoldberg/status/1845515843787960661

## DeFiHackLabs
Runnable PoC: src/test/2024-10/MorphoBlue_exp.sol
