---
id: "20240716"
title: Lifiprotocol — Incorrect input validation
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-07/Lifiprotocol_exp.sol
chains: [ethereum]
loss_usd: 10000000
---

## Invariant broken
Lifiprotocol — Incorrect input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$10M USD lost).

## Mechanism
Real on-chain exploit of Lifiprotocol on ethereum. Root cause tagged 'Incorrect input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xd82fe84e63b1aa52e1ce540582ee0895ba4a71ec5e7a632a3faa1aff3e763873
- https://x.com/danielvf/status/1505689981385334784

## DeFiHackLabs
Runnable PoC: src/test/2024-07/Lifiprotocol_exp.sol
