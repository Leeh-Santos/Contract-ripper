---
id: "20261026"
title: SafeApprovalSquat
class: signature
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/SafeApprovalSquat_exp.sol
chains: [avalanche]
loss_usd: 7450000
---

## Invariant broken
SafeApprovalSquat — an attacker extracted value the protocol's accounting assumed was safe
(~$7.45M USD (3,078,123 USDC + 351,374 WAVAX + 183.74 WETH.e + 10.77 BTC.b) lost).

## Mechanism
the Safe held standing unlimited ERC20 approvals (USDC, WAVAX, WETH.e, BTC.b) set 2026-03-07 and never revoked to a counterfactual address that was empty on Avalanche. That address is the 13th CREATE output of a Safe CreateCall instance which is itself the deterministic CREATE2 output of the Safe Singleton Factory (salt 0, fixed initcode). An ERC20 approval is granted to an address, not to a specific caller, so any fresh EOA can reproduce the same CREATE2-then-CREATE math, occupy the address and call transferFrom to spend the approvals, with no Safe key, signature or role

## Tell (how detection spots it)
Class: signature. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/SafeApprovalSquat_exp.sol
