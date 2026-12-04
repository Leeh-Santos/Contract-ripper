---
id: "20260110"
title: FutureSwap — Unit Mismatch
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-01/futureswap_exp.sol
chains: []
loss_usd: 394742
---

## Invariant broken
FutureSwap — Unit Mismatch — an attacker extracted value the protocol's accounting assumed was safe
(~$394,742.852305 USDC.e (+ 67.5743 WETH drained from victim inventory) lost).

## Mechanism
Real on-chain exploit of FutureSwap. Root cause tagged 'Unit Mismatch'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Unit Mismatch). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://skylens.certik.com/tx/arb/0xe1e6aa5332deaf0fa0a3584113c17bedc906148730cbbc73efae16306121687b
- https://x.com/nn0b0dyyy/status/2009922304927731717?s=20

## DeFiHackLabs
Runnable PoC: src/test/2026-01/futureswap_exp.sol
