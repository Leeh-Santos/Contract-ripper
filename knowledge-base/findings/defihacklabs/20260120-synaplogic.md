---
id: "20260120"
title: SynapLogic — Business Logic Flaw
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-01/SynapLogic_exp.sol
chains: []
loss_usd: 27
---

## Invariant broken
SynapLogic — Business Logic Flaw — an attacker extracted value the protocol's accounting assumed was safe
(~$27.6 ETH & ~3450 USDC lost).

## Mechanism
Real on-chain exploit of SynapLogic. Root cause tagged 'Business Logic Flaw'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Business Logic Flaw). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://skylens.certik.com/tx/base/0xc54c00046364b6e889db18c73beee9b81df6b5ca822b6d262b3d30cdf376c4b1
- https://x.com/hklst4r/status/2013440353844461979?s=20,
- https://x.com/nn0b0dyyy/status/2013445844394279260?s=20,
- https://x.com/Phalcon_xyz/status/2013439544595562898
- https://github.com/anon-cBE4/anon-cBE4/blob/main/writeups/SynapLogic_attack_analyze.md
- https://x.com/CertiKAlert/status/2013440963851755610?s=20,

## DeFiHackLabs
Runnable PoC: src/test/2026-01/SynapLogic_exp.sol
