---
id: "20231128"
title: FiberRouter — input validation
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/FiberRouter_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
FiberRouter — input validation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of FiberRouter. Root cause tagged 'input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x7260ad0e4769ae68f0a680356c63140353c18d7be1b86a8c4e99a0fc3b6842c1
- https://x.com/MetaSec_xyz/status/1729323254610002277

## DeFiHackLabs
Runnable PoC: src/test/2023-11/FiberRouter_exp.sol
