---
id: "20260923"
title: PancakeV3SwapHelper — Signed Swap Delta Accounting Error
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/PancakeV3SwapHelper_exp.sol
chains: [bsc]
loss_usd: 1648868884
---

## Invariant broken
PancakeV3SwapHelper — Signed Swap Delta Accounting Error — an attacker extracted value the protocol's accounting assumed was safe
(~$1.6488688845 BNB (~$1.3K) lost).

## Mechanism
Real on-chain exploit of PancakeV3SwapHelper on bsc. Root cause tagged 'Signed Swap Delta Accounting Error'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Signed Swap Delta Accounting Error). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/exvulsec/status/2102687289730310458

## DeFiHackLabs
Runnable PoC: src/test/2026-09/PancakeV3SwapHelper_exp.sol
