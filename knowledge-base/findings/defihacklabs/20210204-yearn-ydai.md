---
id: "20210204"
title: Yearn YDai — Slippage proection absent
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2021-02/Yearn_ydai_exp.sol
chains: [ethereum]
loss_usd: 11000000
---

## Invariant broken
Yearn YDai — Slippage proection absent — an attacker extracted value the protocol's accounting assumed was safe
(~$11M US$ lost).

## Mechanism
Real on-chain exploit of Yearn YDai on ethereum. Root cause tagged 'Slippage proection absent'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Slippage proection absent). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://gist.github.com/xu3kev/cb1992269c429647d24b6759aff6261c
- https://github.com/yearn/yearn-security/blob/master/disclosures/2021-02-04.md

## DeFiHackLabs
Runnable PoC: src/test/2021-02/Yearn_ydai_exp.sol
