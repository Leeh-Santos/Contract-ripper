---
id: "20260921"
title: TheRedVillage
class: upgradeable-proxy
severity: high
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-09/TheRedVillage_exp.sol
chains: []
loss_usd: 0
---

## Invariant broken
TheRedVillage — an attacker extracted value the protocol's accounting assumed was safe
(loss not recorded).

## Mechanism
ungated PolygonTRVRouter forwardRequest relays an attacker-supplied upgradeTo through the router's _authorizeUpgrade role on the SeasonService UUPS proxy, installing a malicious implementation that uses the proxy's TRVZooKeeper roles to pull every player's approved WETH and sweep the vault

## Tell (how detection spots it)
Class: upgradeable-proxy. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-09/TheRedVillage_exp.sol
