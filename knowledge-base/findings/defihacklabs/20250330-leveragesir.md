---
id: "20250330"
title: LeverageSIR — Storage SLOT1 collision
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/LeverageSIR_exp.sol
chains: [ethereum]
loss_usd: 353800
---

## Invariant broken
LeverageSIR — Storage SLOT1 collision — an attacker extracted value the protocol's accounting assumed was safe
(~$353.8 K (17814,86 USDC, 1,4085 WBTC, 119,87 WETH) lost).

## Mechanism
Real on-chain exploit of LeverageSIR on ethereum. Root cause tagged 'Storage SLOT1 collision'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Storage SLOT1 collision). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2025-03/LeverageSIR_exp.sol
