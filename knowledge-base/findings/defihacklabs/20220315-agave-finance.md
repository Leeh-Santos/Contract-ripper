---
id: "20220315"
title: Agave Finance — ERC667 Reentrancy
class: reentrancy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-03/Agave_exp.sol
chains: [gnosis]
loss_usd: 1500000
---

## Invariant broken
Agave Finance — ERC667 Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$1.5M US$ lost).

## Mechanism
Real on-chain exploit of Agave Finance on gnosis. Root cause tagged 'ERC667 Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: ERC667 Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://github.com/Agave-DAO/protocol-v2/commit/31922797ba110ddb3e908936b940b40221b7e190#diff-d237d9f48e3d6657a5f94c89b903c5003cba6f9a286e26eff509cb44a3f4ee8f
- https://medium.com/agavefinance/agave-exploit-reentrancy-in-liquidation-call-51ae407bc56
- https://twitter.com/Mudit__Gupta/status/1503783633877827586

## DeFiHackLabs
Runnable PoC: src/test/2022-03/Agave_exp.sol
