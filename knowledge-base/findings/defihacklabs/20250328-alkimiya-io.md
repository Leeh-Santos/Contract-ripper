---
id: "20250328"
title: Alkimiya_IO — unsafecast
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/Alkimiya_io_exp.sol
chains: [ethereum]
loss_usd: 95500
---

## Invariant broken
Alkimiya_IO — unsafecast — an attacker extracted value the protocol's accounting assumed was safe
(~$95.5 K (1.14015390 WBTC) lost).

## Mechanism
Real on-chain exploit of Alkimiya_IO on ethereum. Root cause tagged 'unsafecast'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: unsafecast). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/rotcivegaf

## DeFiHackLabs
Runnable PoC: src/test/2025-03/Alkimiya_io_exp.sol
