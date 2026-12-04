---
id: "20220300"
title: HundredFinance
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-03/HundredFinance_exp.sol
chains: [gnosis]
loss_usd: 0
---

## Invariant broken
HundredFinance — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of HundredFinance on gnosis. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://dashboard.tenderly.co/tx/xdai/0x534b84f657883ddc1b66a314e8b392feb35024afdec61dfe8e7c510cfac1a098
- https://github.com/compound-finance/compound-protocol/issues/141
- https://github.com/Hephyrius/Immuni-Hundred-POC*/

## DeFiHackLabs
Runnable PoC: src/test/2022-03/HundredFinance_exp.sol
