---
id: "20231024"
title: MaestroRouter2 — Arbitrary External Call
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/MaestroRouter2_exp.sol
chains: [ethereum]
loss_usd: 280
---

## Invariant broken
MaestroRouter2 — Arbitrary External Call — an attacker extracted value the protocol's accounting assumed was safe
(~$280 ETH lost).

## Mechanism
Real on-chain exploit of MaestroRouter2 on ethereum. Root cause tagged 'Arbitrary External Call'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Arbitrary External Call). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/Phalcon_xyz/status/1717014871836098663
- https://twitter.com/BeosinAlert/status/1717013965203804457

## DeFiHackLabs
Runnable PoC: src/test/2023-10/MaestroRouter2_exp.sol
