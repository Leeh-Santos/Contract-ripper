---
id: "20260328"
title: VTSwapHook — Pricing Error in UniswapV4 Hook
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-03/VTSwapHook_exp.sol
chains: [arbitrum]
loss_usd: 4507034
---

## Invariant broken
VTSwapHook — Pricing Error in UniswapV4 Hook — an attacker extracted value the protocol's accounting assumed was safe
(~$4,507,034.03 vATH + 2,007,935.14 ATH lost).

## Mechanism
Real on-chain exploit of VTSwapHook on arbitrum. Root cause tagged 'Pricing Error in UniswapV4 Hook'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Pricing Error in UniswapV4 Hook). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2038647146098954283

## DeFiHackLabs
Runnable PoC: src/test/2026-03/VTSwapHook_exp.sol
