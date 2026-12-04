---
id: "20240714"
title: Minterest — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-07/Minterest_exp.sol
chains: []
loss_usd: 427
---

## Invariant broken
Minterest — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$427 ETH lost).

## Mechanism
Real on-chain exploit of Minterest. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/mantle/0xb3c4c313a8d3e2843c9e6e313b199d7339211cdc70c2eca9f4d88b1e155fd6bd
- https://mantlescan.info/address/0x618f768af6291705eb13e0b2e96600b3851911d1
- https://mantlescan.info/address/0x5fdac50aa48e3e86299a04ad18a68750b2074d2d

## DeFiHackLabs
Runnable PoC: src/test/2024-07/Minterest_exp.sol
