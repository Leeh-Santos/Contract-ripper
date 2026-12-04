---
id: "20221000"
title: TransitSwap
class: accounting-drift
severity: critical
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-10/TransitSwap_exp.sol
chains: [bsc]
loss_usd: 21000000
---

## Invariant broken
TransitSwap — an attacker extracted value the protocol's accounting assumed was safe
(~$over $21 Million lost).

## Mechanism
Real on-chain exploit of TransitSwap on bsc. Root cause tagged 'accounting-drift'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://twitter.com/TransitFinance/status/1576463550557483008
- https://twitter.com/1nf0s3cpt/status/1576511552592543745
- https://twitter.com/BeosinAlert/status/1576387705076084736
- https://www.numencyber.com/transit-swap-hack-analysis/
- https://quillaudits.medium.com/transit-finance-28-9m-exploit-analysis-quillaudits-5d8228956102
- https://medium.com/@sharkteam/approval-and-verification-vulnerability-analysis-of-transitswap-security-incident-89cfe999a1ef

## DeFiHackLabs
Runnable PoC: src/test/2022-10/TransitSwap_exp.sol
