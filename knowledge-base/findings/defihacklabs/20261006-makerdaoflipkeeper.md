---
id: "20261006"
title: MakerDAOFlipKeeper
class: upgradeable-proxy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/MakerDAOFlipKeeper_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
MakerDAOFlipKeeper — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
the dormant ETH-A flip-keeper proxy's drain selector has no ds-auth check, so anyone can call it to make the keeper vat.hope() a caller-supplied worker and then deal its four undealt 2020 ETH-A auctions and flux/exit the freed 200 WETH of collateral out

## Tell (how detection spots it)
Class: upgradeable-proxy. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/MakerDAOFlipKeeper_exp.sol
