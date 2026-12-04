---
id: "20261028"
title: ZkLinkNova
class: bridge-logic
severity: medium
source: DeFiHackLabs
ref: https://github.com/SunWeb3Sec/DeFiHackLabs/blob/main/src/test/2026-10/ZkLinkNovaBridge_exp.sol
chains: [ethereum]
loss_usd: 783000
---

## Invariant broken
ZkLinkNova — an attacker extracted value the protocol's accounting assumed was safe
(~$783K USD (reported, across both exploit txs); this PoC reconstructs the lost).

## Mechanism
zkLink Nova's L1 Arbitrator authenticates a cross-chain claim with a transient finalizeMessageHash that claimMessage never clears and never re-checks per call, and the SyncL2TxHashRelayer that feeds it is public with no role, so an attacker populates a valid transient hash with one relay call then reuses it in a second call that points the claim target at EthereumGateway.sendMessage, which runs ZkLink.syncBatchRoot under the gateway identity and installs an attacker-chosen l2LogsRootHash for a batch, after which withdrawals finalize against forged proofs that the real on-chain verifier accepts

## Tell (how detection spots it)
Class: bridge-logic. Match the shape against this incident when the target shows the
same pattern. Cross-check the PoC for the concrete call sequence.

## References
- (see DeFiHackLabs PoC header for post-mortem links)

## DeFiHackLabs
Runnable PoC: src/test/2026-10/ZkLinkNovaBridge_exp.sol
