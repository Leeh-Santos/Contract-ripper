---
id: "20260625"
title: LixirPermitDrain — Broken Signature Verification
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/LixirPermitDrain_exp.sol
chains: [ethereum]
loss_usd: 2
---

## Invariant broken
LixirPermitDrain — Broken Signature Verification — an attacker extracted value the protocol's accounting assumed was safe
(~$2.60 ETH, 4,477.72 USDC, 3,609.95 USDT, 24,182.56 LIX lost).

## Mechanism
Real on-chain exploit of LixirPermitDrain on ethereum. Root cause tagged 'Broken Signature Verification'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Broken Signature Verification). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2070362661691207935

## DeFiHackLabs
Runnable PoC: src/test/2026-06/LixirPermitDrain_exp.sol
