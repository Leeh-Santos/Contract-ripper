---
id: "20260507"
title: TrustedVolumes — Signature Replay
class: signature
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-05/TrustedVolumes_exp.sol
chains: []
loss_usd: 5870000
---

## Invariant broken
TrustedVolumes — Signature Replay — an attacker extracted value the protocol's accounting assumed was safe
(~$5.87M USD lost).

## Mechanism
Real on-chain exploit of TrustedVolumes. Root cause tagged 'Signature Replay'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: signature (DeFiHackLabs tag: Signature Replay). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://rekt.news/trustedvolumes-rekt
- https://www.darknavy.org/web3/exploits/trustedvolumes-rfq-proxy-drain/
- https://blog.verichains.io/p/trustedvolumes-exploit-analysis

## DeFiHackLabs
Runnable PoC: src/test/2026-05/TrustedVolumes_exp.sol
