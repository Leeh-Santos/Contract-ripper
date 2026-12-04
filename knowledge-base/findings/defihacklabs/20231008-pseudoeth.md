---
id: "20231008"
title: pSeudoEth — Pool manipulation
class: oracle-manipulation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-10/pSeudoEth_exp.sol
chains: [ethereum]
loss_usd: 1
---

## Invariant broken
pSeudoEth — Pool manipulation — an attacker extracted value the protocol's accounting assumed was safe
(~$1.4 ETH lost).

## Mechanism
Real on-chain exploit of pSeudoEth on ethereum. Root cause tagged 'Pool manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: Pool manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/CertiKAlert/status/1710979615164944729

## DeFiHackLabs
Runnable PoC: src/test/2023-10/pSeudoEth_exp.sol
