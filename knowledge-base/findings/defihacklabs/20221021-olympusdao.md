---
id: "20221021"
title: OlympusDAO — No input validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/OlympusDao_exp.sol
chains: [ethereum]
loss_usd: 292000
---

## Invariant broken
OlympusDAO — No input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$292K (30,437 OHM) lost).

## Mechanism
Real on-chain exploit of OlympusDAO on ethereum. Root cause tagged 'No input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: No input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1583416829237526528
- https://blog.solidityscan.com/olympus-dao-hack-analysis-f07d2a64f5ee
- https://mirror.xyz/0xbanky.eth/c7G9ZfTB8pzQ5cCMw5UhdFehmR6l0fVqd_B-ZuXz2_o

## DeFiHackLabs
Runnable PoC: src/test/2022-10/OlympusDao_exp.sol
