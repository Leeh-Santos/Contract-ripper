---
id: "20221006"
title: RES-Token — pair manipulate
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/RES_exp2.sol
chains: [bsc]
loss_usd: 290671
---

## Invariant broken
RES-Token — pair manipulate — an attacker extracted value the protocol's accounting assumed was safe
(~$290,671 USDT lost).

## Mechanism
Real on-chain exploit of RES-Token on bsc. Root cause tagged 'pair manipulate'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: pair manipulate). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BlockSecTeam/status/1578120337509662721
- https://x.com/AnciliaInc/status/1578119778446680064
- https://quillaudits.medium.com/res-token-290k-flash-loan-exploit-quillaudits-9300657fff7b

## DeFiHackLabs
Runnable PoC: src/test/2022-10/RES_exp2.sol
