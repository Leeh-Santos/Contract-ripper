---
id: "20230715"
title: USDTStakingContract28 — Lack of access control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/USDTStakingContract28_exp.sol
chains: [ethereum]
loss_usd: 20999
---

## Invariant broken
USDTStakingContract28 — Lack of access control — an attacker extracted value the protocol's accounting assumed was safe
(~$20999 USD lost).

## Mechanism
Real on-chain exploit of USDTStakingContract28 on ethereum. Root cause tagged 'Lack of access control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Lack of access control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xfc872bf5ca8f04b18b82041ec563e4abf2e31e1fc27d1ea5dee39bc8a79d2d06
- https://x.com/DecurityHQ/status/1680117291013267456

## DeFiHackLabs
Runnable PoC: src/test/2023-07/USDTStakingContract28_exp.sol
