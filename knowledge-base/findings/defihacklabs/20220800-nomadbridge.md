---
id: "20220800"
title: NomadBridge
class: bridge-logic
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-08/NomadBridge_exp.sol
chains: [ethereum]
loss_usd: 152000000
---

## Invariant broken
NomadBridge — an attacker extracted value the protocol's accounting assumed was safe
(~$152M US$ lost).

## Mechanism
Real on-chain exploit of NomadBridge on ethereum. Root cause tagged 'bridge-logic'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://github.com/nomad-xyz/docs/blob/1ff0c55dba2a842c811468c57793ff9a6542ef0f/docs/public/Nomad-Audit.pdf
- https://twitter.com/samczsun/status/1554252024723546112
- https://twitter.com/paradigmeng420/status/1554249610574450688
- https://twitter.com/0xfoobar/status/1554269062653411334
- https://twitter.com/CertiKAlert/status/1554305088037978113
- https://twitter.com/BeosinAlert/status/1554303803218083842

## DeFiHackLabs
Runnable PoC: src/test/2022-08/NomadBridge_exp.sol
