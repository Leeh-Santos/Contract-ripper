---
id: "20250527"
title: UsualMoney — Arbitrage
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/UsualMoney_exp.sol
chains: [ethereum]
loss_usd: 43000
---

## Invariant broken
UsualMoney — Arbitrage — an attacker extracted value the protocol's accounting assumed was safe
(~$43k USD lost).

## Mechanism
Real on-chain exploit of UsualMoney on ethereum. Root cause tagged 'Arbitrage'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrage). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.quadrigainitiative.com/hackfraudscam/usualmoneyusdssyncvaultpricingarbitrageexploit.php
- https://x.com/BlockSecTeam/status/1927601457815040283
- https://x.com/tonykebot/status/1927603610180788499

## DeFiHackLabs
Runnable PoC: src/test/2025-05/UsualMoney_exp.sol
