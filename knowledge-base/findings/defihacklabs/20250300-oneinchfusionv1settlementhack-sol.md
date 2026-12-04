---
id: "20250300"
title: OneInchFusionV1SettlementHack.sol
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-03/OneInchFusionV1SettlementHack.sol_exp.sol
chains: [ethereum]
loss_usd: 4500000
---

## Invariant broken
OneInchFusionV1SettlementHack.sol — an attacker extracted value the protocol's accounting assumed was safe
(~$4.5M lost).

## Mechanism
Real on-chain exploit of OneInchFusionV1SettlementHack.sol on ethereum. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://x.com/DecurityHQ/status/1898069385199153610
- https://blog.decurity.io/yul-calldata-corruption-1inch-postmortem-a7ea7a53bfd9
- https://web.archive.org/web/20230422045124/https://blog.1inch.io/fusion-swap-resolving-onchain-component/
- https://blog.1inch.io/fusion-swap-resolving-the-offchain-component/
- https://blog.1inch.io/fusion-mode-swap-resolving-45a9203f95e9/
- https://github.com/1inch/fusion-protocol/blob/934a8e7db4b98258c4c734566e8fcbc15b818ab5/contracts/Settlement.sol

## DeFiHackLabs
Runnable PoC: src/test/2025-03/OneInchFusionV1SettlementHack.sol_exp.sol
