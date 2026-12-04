---
id: "20261006"
title: SetProtocol
class: flashloan-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/SetProtocolETHMACOAPY_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
SetProtocol — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
a second RebalancingSetTokenV3 vault (ETHMACOAPY) hit by the same permissionless actualizeFee() divCeil rounding, the attacker issues the rebalancing set then donates the residual base set into the vault own backing so the zero-fee recompute bumps unitShares from 12253 to 12264, then redeems the same quantity for more collateral than was deposited, the ~116,000 WETH issue/redeem size supplied fee-free by an Aave-v3-fork flash loan

## Tell (how detection spots it)
Class: flashloan-logic. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/SetProtocolETHMACOAPY_exp.sol
