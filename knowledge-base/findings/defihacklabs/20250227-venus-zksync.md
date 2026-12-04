---
id: "20250227"
title: Venus_ZKSync — Donation Attack
class: erc4626-inflation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-02/Venus_ZKSync_exp.sol
chains: [zksync]
loss_usd: 0
---

## Invariant broken
Venus_ZKSync — Donation Attack — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Venus_ZKSync on zksync. Root cause tagged 'Donation Attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: erc4626-inflation (DeFiHackLabs tag: Donation Attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://community.venus.io/t/post-mortem-wusdm-donation-attack-on-venus-zksync/5004

## DeFiHackLabs
Runnable PoC: src/test/2025-02/Venus_ZKSync_exp.sol
