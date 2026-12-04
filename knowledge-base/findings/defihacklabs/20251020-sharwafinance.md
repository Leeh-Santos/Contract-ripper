---
id: "20251020"
title: SharwaFinance — Post Insolvency Check
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2025-10/SharwaFinance_exp.sol
chains: [arbitrum]
loss_usd: 146000
---

## Invariant broken
SharwaFinance — Post Insolvency Check — an attacker extracted value the protocol's accounting assumed was safe
(~$146,000 USD lost).

## Mechanism
Real on-chain exploit of SharwaFinance on arbitrum. Root cause tagged 'Post Insolvency Check'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Post Insolvency Check). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/arbitrum/0xd64729c528e6689cb18b0c90345ab0c9ed18fea44247c89af2f1374643fc89c2?line=-1
- https://app.blocksec.com/explorer/tx/arbitrum/0x9f8b4841f805ec50cc6632068f759216d85633fbbe34afde86b97bbc41c23ead
- https://x.com/phalcon_xyz/status/1980219745480946087?s=46
- https://blog.verichains.io/p/vulnerability-analysis-deconstructing?utm_source=chatgpt.com

## DeFiHackLabs
Runnable PoC: src/test/2025-10/SharwaFinance_exp.sol
