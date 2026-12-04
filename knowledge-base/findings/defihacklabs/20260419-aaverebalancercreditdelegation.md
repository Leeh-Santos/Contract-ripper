---
id: "20260419"
title: AaveRebalancerCreditDelegation — Arbitrary External Call / Credit Delegation Abuse
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/AaveRebalancerCreditDelegation_exp.sol
chains: [avalanche]
loss_usd: 6999
---

## Invariant broken
AaveRebalancerCreditDelegation — Arbitrary External Call / Credit Delegation Abuse — an attacker extracted value the protocol's accounting assumed was safe
(~$6,999.91 WAVAX lost).

## Mechanism
Real on-chain exploit of AaveRebalancerCreditDelegation on avalanche. Root cause tagged 'Arbitrary External Call / Credit Delegation Abuse'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call / Credit Delegation Abuse). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2046504796463808991

## DeFiHackLabs
Runnable PoC: src/test/2026-04/AaveRebalancerCreditDelegation_exp.sol
