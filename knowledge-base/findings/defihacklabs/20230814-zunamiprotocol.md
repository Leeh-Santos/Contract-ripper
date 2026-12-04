---
id: "20230814"
title: ZunamiProtocol — Price Manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-08/Zunami_exp.sol
chains: [ethereum]
loss_usd: 2000000
---

## Invariant broken
ZunamiProtocol — Price Manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$2M USD$ lost).

## Mechanism
Real on-chain exploit of ZunamiProtocol on ethereum. Root cause tagged 'Price Manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1690877589005778945
- https://twitter.com/BlockSecTeam/status/1690931111776358400

## DeFiHackLabs
Runnable PoC: src/test/2023-08/Zunami_exp.sol
