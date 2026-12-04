---
id: "20240228"
title: SMOOFSStaking — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/SMOOFSStaking_exp.sol
chains: [polygon]
loss_usd: 0
---

## Invariant broken
SMOOFSStaking — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$Unclear lost).

## Mechanism
Real on-chain exploit of SMOOFSStaking on polygon. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/polygon/0xde51af983193b1be3844934b2937a76c19610ddefcdd3ffcf127db3e68749a50
- https://twitter.com/AnciliaInc/status/1762893563103428783

## DeFiHackLabs
Runnable PoC: src/test/2024-02/SMOOFSStaking_exp.sol
