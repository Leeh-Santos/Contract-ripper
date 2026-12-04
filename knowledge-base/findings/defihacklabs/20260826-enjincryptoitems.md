---
id: "20260826"
title: EnjinCryptoItems — unprotected registry reinitialization, manager takeover
class: upgradeable-proxy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-08/EnjinCryptoItems_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
EnjinCryptoItems — unprotected registry reinitialization, manager takeover — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of EnjinCryptoItems. Root cause tagged 'unprotected registry reinitialization, manager takeover'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: upgradeable-proxy (DeFiHackLabs tag: unprotected registry reinitialization, manager takeover). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-08/EnjinCryptoItems_exp.sol
