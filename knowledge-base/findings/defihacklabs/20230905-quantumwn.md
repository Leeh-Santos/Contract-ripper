---
id: "20230905"
title: QuantumWN — Rebasing logic issue
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-09/QuantumWN_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
QuantumWN — Rebasing logic issue — an attacker extracted value the protocol's accounting assumed was safe
(~$0.5 ETH lost).

## Mechanism
Real on-chain exploit of QuantumWN on ethereum. Root cause tagged 'Rebasing logic issue'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Rebasing logic issue). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xa4659632a983b3bfd1b6248fd52d8f247a9fcdc1915f7d38f01008cff285d0bf
- https://x.com/DecurityHQ/status/1699384904218202618

## DeFiHackLabs
Runnable PoC: src/test/2023-09/QuantumWN_exp.sol
