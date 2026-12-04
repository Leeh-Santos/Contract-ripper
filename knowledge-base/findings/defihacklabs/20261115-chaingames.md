---
id: "20261115"
title: ChainGames
class: rounding-precision
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-11/ChainGames_exp.sol
chains: [polygon]
loss_usd: 0
---

## Invariant broken
ChainGames — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Chain Games runs a fork of Polygon's ValidatorShare delegated staking for its CHAIN token, and ValidatorShare.restake() reinvests a holder's accrued liquid rewards into new shares as (rewardPerShare - initialRewardPerShare) * balance, so a freshly created contract that receives shares by ERC20 transfer keeps an initialRewardPerShare of 0 against the validator's already-accrued rewardPerShare and restake() mints it a phantom reward backed by no new stake; buyVoucher, transfer, restake, sellVoucher and unstakeClaimTokens are all reachable by a fresh contract with no role, so the attacker buys a 1,000 CHAIN voucher on the open market, routes the whole balance through a new contract each round so every restake() compounds it at about 2.96%, inflates 1,000 CHAIN of real stake into over 36,007,148 shares, sells them into a legacy unbond, waits out the one-second withdrawal delay and claims, and StakeManager.transferFunds pays the full unbond out of the shared pool of nine delegators

## Tell (how detection spots it)
Class: rounding-precision. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-11/ChainGames_exp.sol
