---
id: "20240724"
title: Spectra_finance — Incorrect input validation
class: accounting-drift
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2024-07/Spectra_finance_exp.sol
chains: [ethereum]
loss_usd: 73000
---

## Invariant broken
Spectra_finance — Incorrect input validation — an attacker extracted value the protocol's accounting assumed was safe
(~$73K USD lost).

## Mechanism
Real on-chain exploit of Spectra_finance on ethereum. Root cause tagged 'Incorrect input validation'. See the runnable PoC and the post-mortem links for the exact sequence.

## Tell (how detection spots it)
Class: accounting-drift (DeFiHackLabs tag: Incorrect input validation). Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- https://app.blocksec.com/explorer/tx/eth/0x491cf8b2a5753fdbf3096b42e0a16bc109b957dc112d6537b1ed306e483d0744
- https://x.com/shoucccc/status/1815981585637990899

## DeFiHackLabs
Runnable PoC: src/test/2024-07/Spectra_finance_exp.sol
