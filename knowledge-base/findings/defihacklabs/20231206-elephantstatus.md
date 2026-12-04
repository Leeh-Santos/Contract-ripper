---
id: "20231206"
title: ElephantStatus — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/ElephantStatus_exp.sol
chains: [bsc]
loss_usd: 165000
---

## Invariant broken
ElephantStatus — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$165K USD$ lost).

## Mechanism
Real on-chain exploit of ElephantStatus on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/bsc/0xd423ae0e95e9d6c8a89dcfed243573867e4aad29ee99a9055728cbbe0a523439
- https://twitter.com/Phalcon_xyz/status/1732354930529435940

## DeFiHackLabs
Runnable PoC: src/test/2023-12/ElephantStatus_exp.sol
