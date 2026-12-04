---
id: "20260600"
title: AztecConnect
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-06/AztecConnect_exp.sol
chains: []
loss_usd: 2190000
---

## Invariant broken
AztecConnect — an attacker extracted value the protocol's accounting assumed was safe
(~$2.19M (908.99 ETH + 270.5K DAI + 167.9 wstETH + yvDAI/yvWETH/LUSD/yvLUSD) lost).

## Mechanism
Real on-chain exploit of AztecConnect. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.cryptotimes.io/2026/06/15/aztec-exploit-drains-2-19m-from-dormant-privacy-protocol/
- https://x.com/aztecFND/status/2066175938887619055

## DeFiHackLabs
Runnable PoC: src/test/2026-06/AztecConnect_exp.sol
