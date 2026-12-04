---
id: "20240705"
title: DeFiPlaza — loss of precision
class: rounding-precision
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-07/DeFiPlaza_exp.sol
chains: [ethereum]
loss_usd: 200000
---

## Invariant broken
DeFiPlaza — loss of precision — an attacker extracted value the protocol's accounting assumed was safe
(~$200k USD lost).

## Mechanism
Real on-chain exploit of DeFiPlaza on ethereum. Root cause tagged 'loss of precision'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: rounding-precision (DeFiHackLabs tag: loss of precision). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xa245deda8553c6e4c575baff9b50ef35abf4c8f990f8f36897696f896f240e3a
- https://x.com/DecurityHQ/status/1809222922998808760

## DeFiHackLabs
Runnable PoC: src/test/2024-07/DeFiPlaza_exp.sol
