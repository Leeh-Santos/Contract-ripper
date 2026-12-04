---
id: "20240222"
title: SwarmMarkets — lack of validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/SwarmMarkets_exp.sol
chains: [ethereum]
loss_usd: 7729
---

## Invariant broken
SwarmMarkets — lack of validation — an attacker extracted value the protocol's accounting assumed was safe
(~$7729 $DAI $USDC lost).

## Mechanism
Real on-chain exploit of SwarmMarkets on ethereum. Root cause tagged 'lack of validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: lack of validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xa4d7ee2ddb9db06961a17e2a5ae71743a266bcb720be138670f4a10e8dfc13e9

## DeFiHackLabs
Runnable PoC: src/test/2024-02/SwarmMarkets_exp.sol
