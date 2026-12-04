---
id: "20250625"
title: Unverified_b5cb — Access Control
class: access-control
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-06/unverified_b5cb_exp.sol
chains: [bsc]
loss_usd: 2000000
---

## Invariant broken
Unverified_b5cb — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$2M USD lost).

## Mechanism
Real on-chain exploit of Unverified_b5cb on bsc. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x8c026c3939f7e2d0376d13e30859fa918a5a567348ca1329836df88bef30c73e
- https://app.blocksec.com/explorer/tx/bsc/0x7708aaedf3d408c47b04d62dac6edd2496637be9cb48852000662d22d2131f44
- https://app.blocksec.com/explorer/tx/bsc/0xf9025e317ce71bc8c055a511fccf0eb4eafd0b8c613da4d5a8e05e139966d6ff
- https://x.com/TenArmorAlert/status/1937761064713941187

## DeFiHackLabs
Runnable PoC: src/test/2025-06/unverified_b5cb_exp.sol
