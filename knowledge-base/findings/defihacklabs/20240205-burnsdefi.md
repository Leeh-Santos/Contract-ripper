---
id: "20240205"
title: BurnsDefi — Price Manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/BurnsDefi_exp.sol
chains: [bsc]
loss_usd: 67000
---

## Invariant broken
BurnsDefi — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$67K lost).

## Mechanism
Real on-chain exploit of BurnsDefi on bsc. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x1d0af3a963682748493f21bf9e955ce3a950bee5817401bf2486db7a0af104b4
- https://twitter.com/pennysplayer/status/1754342573815238946
- https://medium.com/neptune-mutual/how-was-citadel-finance-exploited-a5f9acd0b408

## DeFiHackLabs
Runnable PoC: src/test/2024-02/BurnsDefi_exp.sol
