---
id: "20240201"
title: AffineDeFi — lack of validation userData
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-02/AffineDeFi_exp.sol
chains: [ethereum]
loss_usd: 33
---

## Invariant broken
AffineDeFi — lack of validation userData — an attacker extracted value the protocol's accounting assumed was safe
(~$33 $aEthwstETH lost).

## Mechanism
Real on-chain exploit of AffineDeFi on ethereum. Root cause tagged 'lack of validation userData'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: lack of validation userData). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x03543ef96c26d6c79ff6c24219c686ae6d0eb5453b322e54d3b6a5ce456385e5
- https://twitter.com/Phalcon_xyz/status/1753020812284809440

## DeFiHackLabs
Runnable PoC: src/test/2024-02/AffineDeFi_exp.sol
