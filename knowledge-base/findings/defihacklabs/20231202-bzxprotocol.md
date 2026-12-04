---
id: "20231202"
title: bZxProtocol — Inflation Attack
class: erc4626-inflation
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2023-12/bZx_exp.sol
chains: [ethereum]
loss_usd: 208000
---

## Invariant broken
bZxProtocol — Inflation Attack — an attacker extracted value the protocol's accounting assumed was safe
(~$208K lost).

## Mechanism
Real on-chain exploit of bZxProtocol on ethereum. Root cause tagged 'Inflation Attack'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: erc4626-inflation (DeFiHackLabs tag: Inflation Attack). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x0fc5c0d41e5506fdb9434fab4815a4ff671afc834e47a533b3bed7182ece73b0
- https://app.blocksec.com/explorer/tx/eth/0xb072f2e88058c147d8ff643694b43a42e36525b7173ce1daf76e6c06170b0e77
- https://x.com/MetaSec_xyz/status/1730811240942088263

## DeFiHackLabs
Runnable PoC: src/test/2023-12/bZx_exp.sol
