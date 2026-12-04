---
id: "20260512"
title: SQTokenStaking — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/SQTokenStaking_exp.sol
chains: [bsc]
loss_usd: 346100
---

## Invariant broken
SQTokenStaking — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$346.1K lost).

## Mechanism
Real on-chain exploit of SQTokenStaking on bsc. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/Defi_Nerd_sec/status/2054425936746148148

## DeFiHackLabs
Runnable PoC: src/test/2026-05/SQTokenStaking_exp.sol
