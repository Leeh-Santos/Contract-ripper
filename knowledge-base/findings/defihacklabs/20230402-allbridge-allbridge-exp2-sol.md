---
id: "20230402"
title: Allbridge — FlashLoan price manipulation
class: oracle-manipulation
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-04/Allbridge_exp2.sol
chains: [bsc]
loss_usd: 0
---

## Invariant broken
Allbridge — FlashLoan price manipulation — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Allbridge on bsc. Root cause tagged 'FlashLoan price manipulation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: oracle-manipulation (DeFiHackLabs tag: FlashLoan price manipulation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1642356701100916736
- https://twitter.com/BeosinAlert/status/1642372700726505473
- https://twitter.com/gbaleeeee/status/1642520517788966915

## DeFiHackLabs
Runnable PoC: src/test/2023-04/Allbridge_exp2.sol
