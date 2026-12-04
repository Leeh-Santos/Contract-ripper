---
id: "20230612"
title: Sturdy Finance — Read-Only-Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/Sturdy_exp.sol
chains: [ethereum]
loss_usd: 800000
---

## Invariant broken
Sturdy Finance — Read-Only-Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$800K USD$ lost).

## Mechanism
Real on-chain exploit of Sturdy Finance on ethereum. Root cause tagged 'Read-Only-Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Read-Only-Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://sturdyfinance.medium.com/exploit-post-mortem-49261493307a
- https://twitter.com/AnciliaInc/status/1668081008615325698
- https://twitter.com/BlockSecTeam/status/1668084629654638592

## DeFiHackLabs
Runnable PoC: src/test/2023-06/Sturdy_exp.sol
