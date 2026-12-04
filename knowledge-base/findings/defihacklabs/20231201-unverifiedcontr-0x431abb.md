---
id: "20231201"
title: UnverifiedContr_0x431abb — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/UnverifiedContr_0x431abb_exp.sol
chains: [bsc]
loss_usd: 500000
---

## Invariant broken
UnverifiedContr_0x431abb — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$500K lost).

## Mechanism
Real on-chain exploit of UnverifiedContr_0x431abb on bsc. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://explorer.phalcon.xyz/tx/bsc/0xbeea4ff215b15870e22ed0e4d36ccd595974ffd55c3d75dad2230196cc379a52
- https://explorer.phalcon.xyz/tx/bsc/0xb650e9f4b9eb023ea65b55ca4d088323e3d5bda377880dedb149a7fd3fd5c15f
- https://twitter.com/Phalcon_xyz/status/1730625352953901123

## DeFiHackLabs
Runnable PoC: src/test/2023-12/UnverifiedContr_0x431abb_exp.sol
