---
id: "20240911"
title: AIRBTC_exp — Access control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-09/AIRBTC_exp.sol
chains: [bsc]
loss_usd: 6800
---

## Invariant broken
AIRBTC_exp — Access control — an attacker extracted value the protocol's accounting assumed was safe
(~$6.8k lost).

## Mechanism
Real on-chain exploit of AIRBTC_exp on bsc. Root cause tagged 'Access control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x00e4bbc86369d67e21b1910c4f9178c8257ce96192039a7839bd4d3593e1cd27
- https://x.com/TenArmorAlert/status/1833825098962550802

## DeFiHackLabs
Runnable PoC: src/test/2024-09/AIRBTC_exp.sol
