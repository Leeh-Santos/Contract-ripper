---
id: "20221118"
title: Polynomial — No input validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-11/Polynomial_exp.sol
chains: [ethereum, optimism]
loss_usd: 1400
---

## Invariant broken
Polynomial — No input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$1.4K USD lost).

## Mechanism
Real on-chain exploit of Polynomial on ethereum, optimism. Root cause tagged 'No input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: No input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/optimism/0x9f34ae044cbbf3f1603769dcd90163add48348dde7e1dda41817991935ebfa2f
- https://x.com/peckshield/status/1602216000187174912

## DeFiHackLabs
Runnable PoC: src/test/2022-11/Polynomial_exp.sol
