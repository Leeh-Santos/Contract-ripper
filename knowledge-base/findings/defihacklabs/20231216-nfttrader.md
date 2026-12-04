---
id: "20231216"
title: NFTTrader — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/NFTTrader_exp.sol
chains: [ethereum]
loss_usd: 3000000
---

## Invariant broken
NFTTrader — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$3M (info from hacked.slowmist.io) lost).

## Mechanism
Real on-chain exploit of NFTTrader on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/eth/0xec7523660f8b66d9e4a5931d97ad8b30acc679c973b20038ba4c15d4336b393d
- https://twitter.com/AnciliaInc/status/1736263884217139333
- https://twitter.com/SlowMist_Team/status/1736005523550646535
- https://twitter.com/0xArhat/status/1736038250190651467

## DeFiHackLabs
Runnable PoC: src/test/2023-12/NFTTrader_exp.sol
