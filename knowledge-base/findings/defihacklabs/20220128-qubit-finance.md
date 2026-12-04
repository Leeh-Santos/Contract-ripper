---
id: "20220128"
title: Qubit Finance — Bridge address(0).safeTransferFrom() does not revert
class: bridge-logic
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-01/Qubit_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
Qubit Finance — Bridge address(0).safeTransferFrom() does not revert — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Qubit Finance. Root cause tagged 'Bridge address(0).safeTransferFrom() does not revert'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: bridge-logic (DeFiHackLabs tag: Bridge address(0).safeTransferFrom() does not revert). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2022-01/Qubit_exp.sol
