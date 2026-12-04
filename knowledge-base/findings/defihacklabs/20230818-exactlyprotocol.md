---
id: "20230818"
title: ExactlyProtocol — insufficient validation
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-08/Exactly_exp.sol
chains: [ethereum, optimism]
loss_usd: 7000000
---

## Invariant broken
ExactlyProtocol — insufficient validation — an attacker extracted value the protocol's accounting assumed was safe
(~$7M USD$ lost).

## Mechanism
Real on-chain exploit of ExactlyProtocol on ethereum, optimism. Root cause tagged 'insufficient validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: insufficient validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://medium.com/@exactly_protocol/exactly-protocol-incident-post-mortem-b4293d97e3ed
- https://twitter.com/BlockSecTeam/status/1692533280971936059

## DeFiHackLabs
Runnable PoC: src/test/2023-08/Exactly_exp.sol
