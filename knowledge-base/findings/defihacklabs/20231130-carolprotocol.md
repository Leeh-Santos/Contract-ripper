---
id: "20231130"
title: CAROLProtocol — Price Manipulation Via Reentrancy
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-11/CAROLProtocol_exp.sol
chains: [base]
loss_usd: 53000
---

## Invariant broken
CAROLProtocol — Price Manipulation Via Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$53K lost).

## Mechanism
Real on-chain exploit of CAROLProtocol on base. Root cause tagged 'Price Manipulation Via Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Price Manipulation Via Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/base/0x6462f5e358eb2c7769e6aa59ce43277be4799b297bc4c9503610443b9d56cc24
- https://app.blocksec.com/explorer/tx/base/0xd962d397a7f8b3aadce1622e705b9e33b430e86e0d306d6fb8ccbc5957b4185c
- https://x.com/MetaSec_xyz/status/1730496513359647167

## DeFiHackLabs
Runnable PoC: src/test/2023-11/CAROLProtocol_exp.sol
