---
id: "20240410"
title: BigBangSwap — precission loss
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/BigBangSwap_exp.sol
chains: [bsc]
loss_usd: 5000
---

## Invariant broken
BigBangSwap — precission loss — an attacker extracted value the protocol's accounting assumed was safe
(~$5k $BUSD lost).

## Mechanism
Real on-chain exploit of BigBangSwap on bsc. Root cause tagged 'precission loss'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: precission loss). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/bsc/0x94055664287a565d4867a97ba6d5d2e28c55d10846e3f83355ba84bd1b9280fc
- https://x.com/DecurityHQ/status/1778075039293727143

## DeFiHackLabs
Runnable PoC: src/test/2024-04/BigBangSwap_exp.sol
