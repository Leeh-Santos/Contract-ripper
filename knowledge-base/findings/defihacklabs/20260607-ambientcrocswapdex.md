---
id: "20260607"
title: AmbientCrocSwapDex — Native surplus accounting flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/AmbientCrocSwapDex_exp.sol
chains: [ethereum]
loss_usd: 67
---

## Invariant broken
AmbientCrocSwapDex — Native surplus accounting flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$67.85 ETH after final USDC->WETH conversion and ETH forwarding lost).

## Mechanism
Real on-chain exploit of AmbientCrocSwapDex on ethereum. Root cause tagged 'Native surplus accounting flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Native surplus accounting flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/TenArmorAlert/status/2063816231023427861

## DeFiHackLabs
Runnable PoC: src/test/2026-06/AmbientCrocSwapDex_exp.sol
