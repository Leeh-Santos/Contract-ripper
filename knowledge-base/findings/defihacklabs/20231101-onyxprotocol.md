---
id: "20231101"
title: OnyxProtocol — Precission Loss Vulnerability
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/OnyxProtocol_exp.sol
chains: [ethereum]
loss_usd: 2000000
---

## Invariant broken
OnyxProtocol — Precission Loss Vulnerability — an attacker extracted value the protocol's accounting assumed was safe
(~$2M lost).

## Mechanism
Real on-chain exploit of OnyxProtocol on ethereum. Root cause tagged 'Precission Loss Vulnerability'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Precission Loss Vulnerability). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/eth/0xf7c21600452939a81b599017ee24ee0dfd92aaaccd0a55d02819a7658a6ef635
- https://twitter.com/Phalcon_xyz/status/1719697319824851051
- https://defimon.xyz/attack/mainnet/0xf7c21600452939a81b599017ee24ee0dfd92aaaccd0a55d02819a7658a6ef635
- https://twitter.com/DecurityHQ/status/1719657969925677161

## DeFiHackLabs
Runnable PoC: src/test/2023-11/OnyxProtocol_exp.sol
