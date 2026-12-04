---
id: "20220500"
title: FortressLoans
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-05/FortressLoans_exp.sol
chains: [bsc]
loss_usd: 1048
---

## Invariant broken
FortressLoans — an attacker extracted value the protocol's accounting assumed was safe
(~$1,048 ETH + 400,000 DAI (~3,000,000 US$) lost).

## Mechanism
Real on-chain exploit of FortressLoans on bsc. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://mobile.twitter.com/Fortressloans/status/1523495202115051520
- https://twitter.com/PeckShieldAlert/status/1523489670323404800
- https://twitter.com/BlockSecTeam/status/1523530484877209600
- https://www.certik.com/resources/blog/k6eZOpnK5Kdde7RfHBZgw-fortress-loans-exploit
- https://www.anquanke.com/post/id/273207
- https://www.freebuf.com/articles/blockchain-articles/332879.html

## DeFiHackLabs
Runnable PoC: src/test/2022-05/FortressLoans_exp.sol
