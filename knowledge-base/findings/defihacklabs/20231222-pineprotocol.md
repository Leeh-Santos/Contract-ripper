---
id: "20231222"
title: PineProtocol — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/PineProtocol_exp.sol
chains: [ethereum]
loss_usd: 90000
---

## Invariant broken
PineProtocol — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$90K (info from hacked.slowmist.io) lost).

## Mechanism
Real on-chain exploit of PineProtocol on ethereum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/eth/0x2f328016764ecf1f57fda0f5490087a5ddba83706b51cf518bdbd7e65ae2383b
- https://explorer.phalcon.xyz/tx/eth/0xf4f254c3c6b64ded778b5af292c6ab6ed886c1bdd8988510bdc0ca0cf7f9857e
- https://explorer.phalcon.xyz/tx/eth/0xec7523660f8b66d9e4a5931d97ad8b30acc679c973b20038ba4c15d4336b393d
- https://medium.com/neptune-mutual/analysis-of-the-pine-protocol-exploit-e09dbcb80ca0
- https://twitter.com/MistTrack_io/status/1738131780459430338

## DeFiHackLabs
Runnable PoC: src/test/2023-12/PineProtocol_exp.sol
