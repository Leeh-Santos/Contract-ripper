---
id: "20250830"
title: EverValueCoin — Arbitrage
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-08/EverValueCoin_exp.sol
chains: [arbitrum]
loss_usd: 100000
---

## Invariant broken
EverValueCoin — Arbitrage — an attacker extracted value the protocol's accounting assumed was safe
(~$100k USD lost).

## Mechanism
Real on-chain exploit of EverValueCoin on arbitrum. Root cause tagged 'Arbitrage'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrage). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/SuplabsYi/status/1961906638438445268

## DeFiHackLabs
Runnable PoC: src/test/2025-08/EverValueCoin_exp.sol
