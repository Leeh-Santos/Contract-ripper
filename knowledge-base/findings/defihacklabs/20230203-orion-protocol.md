---
id: "20230203"
title: Orion Protocol — Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-02/Orion_exp.sol
chains: [bsc, ethereum]
loss_usd: 0
---

## Invariant broken
Orion Protocol — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
Real on-chain exploit of Orion Protocol on bsc, ethereum. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/peckshield/status/1621337925228306433
- https://twitter.com/BlockSecTeam/status/1621263393054420992
- https://www.numencyber.com/analysis-of-orionprotocol-reentrancy-attack-with-poc/
- https://github.com/SunWeb3Sec/DeFiHackLabs#20221223---defrost---reentrancy
- https://github.com/SunWeb3Sec/DeFiHackLabs#20221110---dfxfinance---reentrancy

## DeFiHackLabs
Runnable PoC: src/test/2023-02/Orion_exp.sol
