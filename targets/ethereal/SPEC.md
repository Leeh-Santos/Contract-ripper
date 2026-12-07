# SPEC — Ethereal

<!-- Worked example of the SPEC intake (template: templates/SPEC.md). Filled from the
     protocol description. Note invariant #2/#3 below: the C1 drain is a direct
     violation of a STATED invariant — had the team handed this over, the fuzzer would
     have been pointed straight at it rather than inferring it from the code. -->

## 1. What the protocol is
Ethereal is an NFTfi protocol. Users mint ERC-721 "Gems" that are each backed by a fixed
amount of value — either native **ETH** or **wstETH**, depending on the Gem's collection.
`createCollection` / `createGem` (owner) define the mintable types; a collection's
`ethereum` boolean decides whether its Gems are ETH-backed or wstETH-backed. `mint` locks
the backing and issues the NFT; `redeem` burns the NFT and returns the backing. The owner
can pause, set the wstETH address/payout, and withdraw accrued `fees`.

## 2. Stated invariants
- Native **ETH held by the contract ≥ total ETH backing owed** to all outstanding
  ETH-backed Gems, at all times.
- **wstETH held ≥ total wstETH backing owed** to all outstanding wstETH-backed Gems — and
  the ETH and wstETH backing pools are accounted **independently and never cross**.
- `fees` is denominated in a **single, consistent unit of account**; withdrawing fees
  never touches value that backs an outstanding Gem.
- Every outstanding Gem is redeemable for exactly the backing that was locked at mint.
- Total backing locked == Σ(backing of outstanding Gems) + Σ(withdrawable fees), per asset.

## 3. Roles & trust assumptions
- `owner` — can pause/unpause, `createCollection`/`createGem`/`updateGem`/`ceaseGem`,
  `setWstEth`, `setPayout`, `approveWstEth`, `withdrawFees`. ASSUMED honest (centralization
  is a known trade-off — see §6), but must not be able to make the protocol insolvent
  toward honest users even by accident.
- `validator` (if a collection sets one) — authorizes mints for that collection. ASSUMED
  honest & available.
- Everyone else — untrusted. A minter/redeemer may be a fresh unprivileged wallet or a
  contract.

## 4. Threat model (what must NEVER happen)
- A fresh unprivileged wallet (or the owner via normal fee withdrawal) must never leave
  the contract **unable to honor an honest user's `redeem`** — victim: any honest Gem
  holder. Attacker capabilities: mint/redeem across BOTH collection types, a helper
  contract, normal transaction ordering.
- No caller may **mint backing they did not pay for**, or redeem more than they locked.
- wstETH-side activity must not be payable out of the **native-ETH** pool (or vice versa).

## 5. External dependencies / integrations
- **wstETH** — treated in accounting as a unit of backing. ASSUMPTION: the code must not
  conflate wstETH *units* with native-ETH *wei* anywhere they share a variable.
- **ERC-721 safeTransfer** — minters/redeemers may be contracts; `onERC721Received` paths
  must be handled.

## 6. Out of scope / known accepted risks
- Owner centralization (pause, parameter setting) is accepted — BUT an owner action that
  causes insolvency toward honest users is in scope (it violates §2/§4).
- Market price of ETH vs wstETH is not a protocol concern; the protocol only promises to
  return the *same asset and amount* that was locked.
