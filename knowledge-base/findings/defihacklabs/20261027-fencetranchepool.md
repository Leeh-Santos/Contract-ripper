---
id: "20261027"
title: FenceTranchePool
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/FenceTranchePool_exp.sol
chains: [avalanche]
loss_usd: 1012999
---

## Invariant broken
FenceTranchePool — an attacker extracted value the protocol's accounting assumed was safe
(~$1.013M USD (1,013,353.611686 USDC) lost).

## Mechanism
a Valinor Digital tranche pool on Avalanche settles each UTC day by subtracting a scheduled principal payment from the borrower's outstanding principal with no USDC actually repaid, and draw() checks the requested amount against funded principal minus outstanding principal, so at the day rollover the phantom reduction restores draw capacity that was already spent; the borrower side is permissionless, so a fresh contract opens a facility naming itself as borrower, funds the principal with an Aave flash loan and draws it straight back out, then one UTC day later replays the identical draw() calldata to pull the pool's own standing liquidity

## Tell (how detection spots it)
Class: flashloan-logic. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/FenceTranchePool_exp.sol
