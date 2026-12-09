// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "forge-std/Test.sol";
import "forge-std/StdInvariant.sol";
import "./ForkAddresses.sol";

/*//////////////////////////////////////////////////////////////////////////////
  DETECTION-TIME FORK-ECONOMIC FUZZING  (detection-agent Step 3c)

  Logic fuzzing on a local deploy with mocks cannot find flash-loan + oracle attacks:
  it has no real liquidity, no borrowable capital, no manipulable price curve. This
  harness runs the invariant fuzzer ON A MAINNET FORK, so the attacker surface is real:

    * capital    — a Balancer/Aave FLASH LOAN is a fuzzable action ("give the attacker
                   up to 90% of a real pool's liquidity, for free, this tx").
    * price       — a fuzzable SWAP that skews a real AMM pool the target prices off of.
    * ordering    — a nextBlock() action for multi-tx / stale-price style attacks.

  and asserts ECONOMIC invariants:
    * invariant_noSingleTxProfit — no fuzzed flash-loan sequence leaves the attacker
                                    richer than it started (atomic profit = a drain).
    * invariant_backingSolvent    — the protocol never ends below its obligations.

  HOW TO RUN (chain + RPC are selectable):
    bash scripts/fuzz_fork.sh targets/<name> --chain ethereum --rpc $MY_RPC --block 18900000
  The script exports FORK_RPC_URL / FORK_BLOCK; this file reads them. Addresses are
  resolved from ForkAddresses by the forked chain id, and every one actually used is
  asserted to have code — so a wrong default fails loudly.

  WHAT YOU MUST FILL IN  (the per-protocol 10% — grep "TODO"):
    1. TARGET            — the deployed protocol address on this chain.
    2. PROFIT_TOKEN      — the asset the attacker tries to walk away with (often WETH).
    3. _attackBody()     — the fuzzed calls into TARGET (+ the pool to skew).
    4. _obligations()    — what the protocol owes, for the solvency invariant.
  Everything else (fork, flash loan, swap, profit measurement) is wired.
//////////////////////////////////////////////////////////////////////////////*/

interface IERC20 {
    function balanceOf(address) external view returns (uint256);
    function transfer(address, uint256) external returns (bool);
    function approve(address, uint256) external returns (bool);
}

interface IBalancerVault {
    // fee-free flash loan; recipient must repay amounts (+0 fee) before returning
    function flashLoan(address recipient, address[] memory tokens,
                       uint256[] memory amounts, bytes memory userData) external;
}

interface IUniV2Router {
    function swapExactTokensForTokensSupportingFeeOnTransferTokens(
        uint256 amountIn, uint256 amountOutMin, address[] calldata path,
        address to, uint256 deadline) external;
}

/// The fuzzer drives this handler; each external fn is a random action it can call.
contract ForkEconomicHandler is Test {
    ForkAddresses.Chain internal c;

    address public immutable TARGET;        // TODO(1): deployed protocol under test
    address public immutable PROFIT_TOKEN;  // TODO(2): asset the attacker extracts

    uint256 public worstAttackerProfit;     // ghost: max atomic profit seen (wei of PROFIT_TOKEN)
    uint256 internal _action;                // fuzz seed passed into the flash callback

    constructor(ForkAddresses.Chain memory _c, address _target, address _profitToken) {
        c = _c;
        TARGET = _target;
        PROFIT_TOKEN = _profitToken;
    }

    receive() external payable {}

    // ----- ACTION 1: flash-loan-funded atomic attack (capital = real pool liquidity) --
    function flashLoanAttack(uint256 amtSeed, uint256 actionSeed) external {
        if (c.balancerVault == address(0) || PROFIT_TOKEN == address(0)) return;
        uint256 liq = IERC20(PROFIT_TOKEN).balanceOf(c.balancerVault);
        if (liq == 0) return;

        address[] memory tokens = new address[](1);
        uint256[] memory amounts = new uint256[](1);
        tokens[0] = PROFIT_TOKEN;
        amounts[0] = bound(amtSeed, 0, (liq * 9) / 10);  // up to 90% of the pool
        _action = actionSeed;

        uint256 before = IERC20(PROFIT_TOKEN).balanceOf(address(this));
        try IBalancerVault(c.balancerVault).flashLoan(address(this), tokens, amounts, "") {
            uint256 kept = IERC20(PROFIT_TOKEN).balanceOf(address(this));
            if (kept > before) {
                uint256 profit = kept - before;          // net of the repaid loan
                if (profit > worstAttackerProfit) worstAttackerProfit = profit;
            }
        } catch {}
    }

    // Balancer calls this mid-flash-loan. Run the fuzzed attack, then repay.
    function receiveFlashLoan(address[] memory tokens, uint256[] memory amounts,
                              uint256[] memory feeAmounts, bytes memory) external {
        require(msg.sender == c.balancerVault, "only vault");
        _attackBody(_action, tokens[0], amounts[0]);     // the exploit attempt
        for (uint256 i = 0; i < tokens.length; i++) {
            // repay; if the attack didn't earn enough to repay, this reverts and the
            // whole flashLoanAttack try/catch rolls back (no false profit recorded).
            IERC20(tokens[i]).transfer(msg.sender, amounts[i] + feeAmounts[i]);
        }
    }

    // ----- ACTION 2: skew a real AMM pool the target prices off of (cross-tx path) ----
    function swapToSkew(uint256 amtSeed, address tokenIn, address tokenOut) external {
        if (c.uniV2Router == address(0) || tokenIn == address(0) || tokenOut == address(0)) return;
        uint256 bal = IERC20(tokenIn).balanceOf(address(this));
        if (bal == 0) return;
        uint256 amt = bound(amtSeed, 0, bal);
        address[] memory path = new address[](2);
        path[0] = tokenIn; path[1] = tokenOut;
        IERC20(tokenIn).approve(c.uniV2Router, amt);
        try IUniV2Router(c.uniV2Router).swapExactTokensForTokensSupportingFeeOnTransferTokens(
            amt, 0, path, address(this), block.timestamp) {} catch {}
    }

    // ----- ACTION 3: lightweight ordering model (stale price / multi-block attacks) ---
    function nextBlock(uint256 blocks, uint256 secs) external {
        vm.roll(block.number + bound(blocks, 1, 5));
        vm.warp(block.timestamp + bound(secs, 1, 900));
    }

    // ========================= FILL THESE IN (per protocol) =========================

    /// TODO(3): the fuzzed attack body, run WITH borrowed capital in hand. Skew a pool,
    /// call TARGET's value-moving entry points, unwind. Keep calls in try/catch so a
    /// dead path just reverts this attempt instead of aborting the campaign. Example:
    ///   (bool ok,) = TARGET.call(abi.encodeWithSignature("deposit(uint256)", amt)); ok;
    function _attackBody(uint256 actionSeed, address capitalToken, uint256 capital) internal {
        // no-op scaffold — the fuzzer can still exercise flash-loan + repay plumbing.
        actionSeed; capitalToken; capital; TARGET;
    }

    /// TODO(4): total value the protocol OWES right now, denominated like _reserves().
    /// Used by invariant_backingSolvent. Return 0 only if you truly can't express it.
    function obligations() public view returns (uint256) {
        return 0;
    }

    /// Value the protocol HOLDS to meet obligations() (default: its PROFIT_TOKEN balance
    /// — override if backing is multi-asset).
    function reserves() public view returns (uint256) {
        if (PROFIT_TOKEN == address(0)) return 0;
        return IERC20(PROFIT_TOKEN).balanceOf(TARGET);
    }
}

contract ForkEconomicTest is StdInvariant, Test {
    ForkEconomicHandler public handler;

    // How much atomic profit (in PROFIT_TOKEN wei) to tolerate as rounding dust.
    uint256 constant PROFIT_DUST = 0;

    function setUp() public {
        // ---- fork the chain the operator chose (RPC + optional block from env) ----
        string memory rpc = vm.envString("FORK_RPC_URL");
        uint256 blk = vm.envOr("FORK_BLOCK", uint256(0));
        if (blk == 0) vm.createSelectFork(rpc);
        else vm.createSelectFork(rpc, blk);

        ForkAddresses.Chain memory c = ForkAddresses.forChain(block.chainid);
        emit log_named_string("fork chain", c.name);
        emit log_named_uint("chain id", block.chainid);

        // TODO(1)/(2): set these for your target on THIS chain.
        address TARGET = address(0);          // <-- deployed protocol address
        address PROFIT_TOKEN = c.weth;        // <-- asset the attacker extracts (often WETH)

        require(TARGET != address(0),
            "ForkEconomic: set TARGET (the deployed protocol) in setUp()");
        _assertHasCode(TARGET, "TARGET");
        if (c.balancerVault != address(0)) _assertHasCode(c.balancerVault, "balancerVault");
        if (PROFIT_TOKEN != address(0))    _assertHasCode(PROFIT_TOKEN, "PROFIT_TOKEN");

        handler = new ForkEconomicHandler(c, TARGET, PROFIT_TOKEN);
        targetContract(address(handler));
    }

    /// No fuzzed flash-loan sequence may leave the attacker with a net gain. A break =
    /// a single-tx economic drain (the DeFiHackLabs flash-loan/oracle class).
    function invariant_noSingleTxProfit() public view {
        assertLe(handler.worstAttackerProfit(), PROFIT_DUST,
            "ECONOMIC: attacker extracted atomic profit on a fork (flash-loan/oracle drain)");
    }

    /// The protocol must always hold enough to cover what it owes.
    function invariant_backingSolvent() public view {
        assertGe(handler.reserves(), handler.obligations(),
            "ECONOMIC: protocol reserves < obligations on a fork");
    }

    function _assertHasCode(address a, string memory what) internal {
        if (a.code.length == 0) {
            emit log_named_address(string.concat("NO CODE at ", what), a);
            revert("ForkEconomic: address has no code at this fork block (fix ForkAddresses or your fork)");
        }
    }
}
