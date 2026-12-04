---
id: "20240402"
title: HoppyFrogERC — business logic flaw
class: accounting-drift
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-04/HoppyFrogERC_exp.sol
chains: [ethereum]
loss_usd: 0
---

## Invariant broken
HoppyFrogERC — business logic flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$0.3 ETH lost).

## Mechanism
Real on-chain exploit of HoppyFrogERC on ethereum. Root cause tagged 'business logic flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: business logic flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x6fb7f8e9eb09d6ae17dbe82b2b42f46f64fb9c3197438b68ecf03e832d5fc791
- https://x.com/ChainAegis/status/1775351437410918420

## DeFiHackLabs
Runnable PoC: src/test/2024-04/HoppyFrogERC_exp.sol
