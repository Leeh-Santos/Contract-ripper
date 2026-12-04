---
id: "20261124"
title: BiswapPoolV3
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-11/BiswapPoolV3_exp.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
BiswapPoolV3 — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
BiswapPoolV3 is an iZiSwap-style discretized-liquidity DEX whose burn() delegates to LiquidityModule.burn, which always calls _updateLiquidity with a negative delta to remove the burnt liquidity from the position record and the per-point deltas, but only decrements the pool's active liquidity state.liquidity inside an if (withRet.yc > 0 || withRet.xc > 0) block, where yc and xc are the amounts withdrawn at the current price point; when a position sits at an extreme low point and is burnt in pieces small enough that withdrawnLiquidityY * sqrtPrice_96 / 2**96 floors to zero (with the X leg zero because liquidityX is zero), both yc and xc are zero and the block is skipped, so the position liquidity leaves accounting while state.liquidity keeps it as phantom active liquidity that a later swap converts into the pool's real tokens; mint, burn and swap are all external with only a reentrancy lock and no role or whitelist, so the attacker flash-borrows WBNB, swaps it into the pool to push the price to the extreme low point, mints a position across that point, burns it in ten rounding-to-zero slices, then swaps back against the phantom liquidity to pull the pool's WBNB and BUSD out

## Tell (how detection spots it)
Class: oracle-manipulation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-11/BiswapPoolV3_exp.sol
