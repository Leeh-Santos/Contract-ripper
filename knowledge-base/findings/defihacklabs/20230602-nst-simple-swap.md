---
id: "20230602"
title: NST Simple Swap — Unverified contract, wrong approval
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-06/NST_exp.sol
chains: [polygon]
loss_usd: 0
---

## Invariant broken
NST Simple Swap — Unverified contract, wrong approval — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of NST Simple Swap on polygon. Root cause tagged 'Unverified contract, wrong approval'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Unverified contract, wrong approval). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/eugenioclrc
- https://discord.com/channels/1100129537603407972/1100129538056396870/1114142216923926528
- https://openchain.xyz/trace/polygon/0xa1f2377fc6c24d7cd9ca084cafec29e5d5c8442a10aae4e7e304a4fbf548be6d

## DeFiHackLabs
Runnable PoC: src/test/2023-06/NST_exp.sol
