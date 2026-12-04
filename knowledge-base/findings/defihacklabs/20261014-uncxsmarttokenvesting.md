---
id: "20261014"
title: UNCXSmartTokenVesting
class: erc4626-inflation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/UNCXSmartTokenVesting_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
UNCXSmartTokenVesting — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
VestingManager pools every deposit of a given token in one contract and release() pays a slice of the full contract balance over a global share count, release() debits that global count but leaves the position's deposited shares in place and cancel() then debits the same shares a second time, so the attacker flash-borrows each token, creates self-owned vestings whose tranches are already elapsed and so instantly releasable, releases and cancels soft helper vestings to shrink the share denominator while donating token straight into the pool to raise the balance, then releases a payout vesting against the corrupted denominator and inflated balance to over-withdraw the other vesters backing tokens across five ERC-20s

## Tell (how detection spots it)
Class: erc4626-inflation. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/UNCXSmartTokenVesting_exp.sol
