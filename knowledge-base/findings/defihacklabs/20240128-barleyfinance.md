---
id: "20240128"
title: BarleyFinance — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-01/BarleyFinance_exp.sol
chains: [ethereum]
loss_usd: 130000
---

## Invariant broken
BarleyFinance — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$130K lost).

## Mechanism
Real on-chain exploit of BarleyFinance on ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x995e880635f4a7462a420a58527023f946710167ea4c6c093d7d193062a33b01
- https://app.blocksec.com/explorer/security-incidents
- https://www.bitget.com/news/detail/12560603890246
- https://twitter.com/Phalcon_xyz/status/1751788389139992824
- https://app.blocksec.com/explorer/tx/eth/0xa685928b5102349a5cc50527fec2e03cb136c233505471bdd4363d0ab077a69a
- https://app.blocksec.com/explorer/tx/eth/0xaaa197c7478063eb1124c8d8b03016fe080e6ec4c4f4a4e6d7f09022084e3390

## DeFiHackLabs
Runnable PoC: src/test/2024-01/BarleyFinance_exp.sol
