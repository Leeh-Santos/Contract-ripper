---
id: "20230723"
title: MintoFinance — Signature Replay
class: signature
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-07/MintoFinance_exp.sol
chains: [bsc]
loss_usd: 9000
---

## Invariant broken
MintoFinance — Signature Replay — an attacker extracted value the protocol's accounting assumed was safe
(~$9k US$ lost).

## Mechanism
Real on-chain exploit of MintoFinance on bsc. Root cause tagged 'Signature Replay'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Signature Replay). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/bsc/0x53be95dc8ffbc80060215133f76f48df35deef3cd7e1803e24b1e2f8aa53440b
- https://twitter.com/bbbb/status/1683180340548890631?s=20

## DeFiHackLabs
Runnable PoC: src/test/2023-07/MintoFinance_exp.sol
