---
id: "20240328"
title: LavaLending — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-03/LavaLending_exp.sol
chains: [arbitrum]
loss_usd: 340000
---

## Invariant broken
LavaLending — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$340K lost).

## Mechanism
Real on-chain exploit of LavaLending on arbitrum. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/arbitrum/0xcb1a2f5eeb1a767ea5ccbc3665351fadc1af135d12a38c504f8f6eb997e9e603
- https://twitter.com/Phalcon_xyz/status/1773546399713345965
- https://hackmd.io/@LavaSecurity/03282024

## DeFiHackLabs
Runnable PoC: src/test/2024-03/LavaLending_exp.sol
