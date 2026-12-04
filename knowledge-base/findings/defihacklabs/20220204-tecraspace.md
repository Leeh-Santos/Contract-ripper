---
id: "20220204"
title: TecraSpace — Any token is destroyed
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2022-02/TecraSpace_exp.sol
chains: [ethereum]
loss_usd: 639222
---

## Invariant broken
TecraSpace — Any token is destroyed — an attacker extracted value the protocol's accounting assumed was safe
(~$639,222 $USDT lost).

## Mechanism
Real on-chain exploit of TecraSpace on ethereum. Root cause tagged 'Any token is destroyed'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Any token is destroyed). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x81e9918e248d14d78ff7b697355fd9f456c6d7881486ed14fdfb69db16631154

## DeFiHackLabs
Runnable PoC: src/test/2022-02/TecraSpace_exp.sol
