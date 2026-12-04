---
id: "20260528"
title: LegendaryMoneyMonNft — ecrecover address(0) Signature Bypass
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/LegendaryMoneyMonNft_exp.sol
chains: []
loss_usd: 85500
---

## Invariant broken
LegendaryMoneyMonNft — ecrecover address(0) Signature Bypass — an attacker extracted value the protocol's accounting assumed was safe
(~$85.5K USD (85,519.47 USDT) lost).

## Mechanism
Real on-chain exploit of LegendaryMoneyMonNft. Root cause tagged 'ecrecover address(0) Signature Bypass'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: ecrecover address(0) Signature Bypass). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/SlowMist_Team/status/2060205558687486441

## DeFiHackLabs
Runnable PoC: src/test/2026-05/LegendaryMoneyMonNft_exp.sol
