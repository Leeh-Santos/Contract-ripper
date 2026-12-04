---
id: "20260407"
title: SquidMulticallAllowanceDrain — Arbitrary Call / Wrong Approval
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-04/SquidMulticallAllowanceDrain_exp.sol
chains: [bsc]
loss_usd: 1
---

## Invariant broken
SquidMulticallAllowanceDrain — Arbitrary Call / Wrong Approval — an attacker extracted value the protocol's accounting assumed was safe
(~$1 ETH lost).

## Mechanism
Real on-chain exploit of SquidMulticallAllowanceDrain on bsc. Root cause tagged 'Arbitrary Call / Wrong Approval'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary Call / Wrong Approval). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2041530294369386806

## DeFiHackLabs
Runnable PoC: src/test/2026-04/SquidMulticallAllowanceDrain_exp.sol
