---
id: "20230317"
title: ParaSpace NFT — Flashloan + scaledBalanceOf Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-03/Paraspace_exp_2.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
ParaSpace NFT — Flashloan + scaledBalanceOf Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of ParaSpace NFT on ethereum. Root cause tagged 'Flashloan + scaledBalanceOf Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Flashloan + scaledBalanceOf Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1636650252844294144
- https://docs.para.space/para-space/protocol-security-and-external-audits/withdrawal-and-borrow-timelock
- https://twitter.com/ParaSpace_NFT/status/1639593663469875205
- https://github.com/para-space/paraspace-core/pull/368/files

## DeFiHackLabs
Runnable PoC: src/test/2023-03/Paraspace_exp_2.sol
