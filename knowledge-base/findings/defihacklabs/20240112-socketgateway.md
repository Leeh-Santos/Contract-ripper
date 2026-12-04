---
id: "20240112"
title: SocketGateway — Lack of calldata validation
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/SocketGateway_exp.sol
chains: [ethereum]
loss_usd: 3300000
---

## Invariant broken
SocketGateway — Lack of calldata validation — an attacker extracted value the protocol's accounting assumed was safe
(~$3.3M US$ lost).

## Mechanism
Real on-chain exploit of SocketGateway on ethereum. Root cause tagged 'Lack of calldata validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack of calldata validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/BeosinAlert/status/1747450173675196674
- https://twitter.com/peckshield/status/1747353782004900274

## DeFiHackLabs
Runnable PoC: src/test/2024-01/SocketGateway_exp.sol
