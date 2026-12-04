---
id: "20231101"
title: SwampFinance — Business Logic Flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/SwampFinance_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
SwampFinance — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$Unclear lost).

## Mechanism
Real on-chain exploit of SwampFinance on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x13e75878a21af9a9b2207f5d9e18f19a43083a9ffbac36df5a7d4d67a52c164f
- https://x.com/MetaSec_xyz/status/1720373044517208261

## DeFiHackLabs
Runnable PoC: src/test/2023-11/SwampFinance_exp.sol
