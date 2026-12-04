---
id: "20220626"
title: XCarnival — Infinite Number of Loans
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-06/XCarnival_exp.sol
chains: [ethereum]
loss_usd: 3087
---

## Invariant broken
XCarnival — Infinite Number of Loans — an attacker extracted value the protocol's accounting assumed was safe
(~$3087 ETH (~3,870,000 US$) lost).

## Mechanism
Real on-chain exploit of XCarnival on ethereum. Root cause tagged 'Infinite Number of Loans'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Infinite Number of Loans). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/XCarnival_Lab/status/1541226298399653888
- https://twitter.com/peckshield/status/1541047171453034501
- https://twitter.com/BlockSecTeam/status/1541070850505723905

## DeFiHackLabs
Runnable PoC: src/test/2022-06/XCarnival_exp.sol
