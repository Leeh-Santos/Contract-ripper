---
id: "20241223"
title: Moonhacker — improper input validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-12/Moonhacker_exp.sol
chains: [ethereum, optimism]
loss_usd: 318900
---

## Invariant broken
Moonhacker — improper input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$318.9 k lost).

## Mechanism
Real on-chain exploit of Moonhacker on ethereum, optimism. Root cause tagged 'improper input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: improper input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://docs.moonwell.fi/moonwell/developers/mtokens/contract-interactions
- https://app.blocksec.com/explorer/tx/optimism/0xd12016b25d7aef681ade3dc3c9d1a1cc12f35b2c99953ff0e0ee23a59454c4fe
- https://blog.solidityscan.com/moonhacker-vault-hack-analysis-ab122cb226f6
- https://x.com/quillaudits_ai/status/1871607695700296041
- https://x.com/CertiKAlert/status/1871347300918030409

## DeFiHackLabs
Runnable PoC: src/test/2024-12/Moonhacker_exp.sol
