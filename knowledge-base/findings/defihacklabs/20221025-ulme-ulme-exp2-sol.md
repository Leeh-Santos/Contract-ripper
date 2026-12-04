---
id: "20221025"
title: ULME — Access Control
class: access-control
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/ULME_exp2.sol
chains: []
loss_usd: 250000
---

## Invariant broken
ULME — Access Control — an attacker extracted value the protocol's accounting assumed was safe
(~$250k US$ which resulted in ~50k profit lost).

## Mechanism
Real on-chain exploit of ULME. Root cause tagged 'Access Control'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: access-control (DeFiHackLabs tag: Access Control). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://phalcon.blocksec.com/tx/bsc/0xdb9a13bc970b97824e082782e838bdff0b76b30d268f1d66aac507f1d43ff4ed
- https://twitter.com/BlockSecTeam/status/1584839309781135361
- https://twitter.com/BeosinAlert/status/1584888021299916801
- https://medium.com/neptune-mutual/decoding-ulme-token-flash-loan-attack-56470d261787

## DeFiHackLabs
Runnable PoC: src/test/2022-10/ULME_exp2.sol
