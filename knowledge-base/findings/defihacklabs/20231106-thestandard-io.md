---
id: "20231106"
title: TheStandard_io — Lack of slippage protection
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/TheStandard_io_exp.sol
chains: [arbitrum]
loss_usd: 290000
---

## Invariant broken
TheStandard_io — Lack of slippage protection — an attacker extracted value the protocol's accounting assumed was safe
(~$290K lost).

## Mechanism
Real on-chain exploit of TheStandard_io on arbitrum. Root cause tagged 'Lack of slippage protection'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Lack of slippage protection). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/arbitrum/0x51293c1155a1d33d8fc9389721362044c3a67e0ac732b3a6ec7661d47b03df9f
- https://twitter.com/Phalcon_xyz/status/1721807569222549518
- https://twitter.com/CertiKAlert/status/1721839125836321195

## DeFiHackLabs
Runnable PoC: src/test/2023-11/TheStandard_io_exp.sol
