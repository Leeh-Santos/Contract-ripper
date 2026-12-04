---
id: "20241210"
title: CloberDEX — Reentrancy
class: reentrancy
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-12/CloberDEX_exp.sol
chains: [base]
loss_usd: 501000
---

## Invariant broken
CloberDEX — Reentrancy — an attacker extracted value the protocol's accounting assumed was safe
(~$501 K US$ (133.7 WETH) lost).

## Mechanism
Real on-chain exploit of CloberDEX on base. Root cause tagged 'Reentrancy'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: reentrancy (DeFiHackLabs tag: Reentrancy). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://www.certik.com/resources/blog/clober-dex-incident-analysis
- https://x.com/peckshield/status/1866443215186088048
- https://blog.solidityscan.com/cloberdex-liquidity-vault-hack-analysis-f22eb960aa6f

## DeFiHackLabs
Runnable PoC: src/test/2024-12/CloberDEX_exp.sol
