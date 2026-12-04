---
id: "20250528"
title: Corkprotocol — Access Control
class: access-control
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-05/Corkprotocol_exp.sol
chains: [ethereum]
loss_usd: 12000000
---

## Invariant broken
Corkprotocol — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$12M USD lost).

## Mechanism
Real on-chain exploit of Corkprotocol on ethereum. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0xfd89cdd0be468a564dd525b222b728386d7c6780cf7b2f90d2b54493be09f64d
- https://x.com/SlowMist_Team/status/1928100756156194955
- https://app.blocksec.com/explorer/tx/eth/0xb54308956e58fc124503e01eaae153e54eb738fd188e476460dba78e61793b45
- https://app.blocksec.com/explorer/tx/eth/0x89ba58edaf9f40dc0c781c40351ba392be31263faa6be3a29c2ee152f271df6d?line=0

## DeFiHackLabs
Runnable PoC: src/test/2025-05/Corkprotocol_exp.sol
