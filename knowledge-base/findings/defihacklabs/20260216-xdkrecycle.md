---
id: "20260216"
title: XDKRecycle — XDK recycle reserve manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-02/XDKRecycle_exp.sol
chains: [bsc]
loss_usd: 6
---

## Invariant broken
XDKRecycle — XDK recycle reserve manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$6.84 WBNB lost).

## Mechanism
Real on-chain exploit of XDKRecycle on bsc. Root cause tagged 'XDK recycle reserve manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: XDK recycle reserve manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DefimonAlerts/status/2024163654631882916

## DeFiHackLabs
Runnable PoC: src/test/2026-02/XDKRecycle_exp.sol
