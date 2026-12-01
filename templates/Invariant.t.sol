// SPDX-License-Identifier: MIT
pragma solidity ^0.8.13;

import "forge-std/Test.sol";
import "forge-std/StdInvariant.sol";

// Foundry INVARIANT test template for the detection-agent.
// Copy to targets/<name>/test/Invariant_<area>.t.sol and fill the TODOs.
//
// Idea: a Handler exposes the protocol's entry points with fuzzed args from fuzzed
// actors. Foundry fires random *sequences* of handler calls, then checks every
// invariant_*() after each sequence. A broken invariant => the fuzzer found an attack
// path. Capture the failing call sequence it prints — that's a half-written PoC.
//
// Run via: bash scripts/fuzz.sh targets/<name>     (or: forge test --match-path ...)

// import "../src/<Target>.sol";

contract Handler is Test {
    // Target target;
    address[] internal actors = [makeAddr("alice"), makeAddr("bob"), makeAddr("attacker")];
    address internal currentActor;

    // Ghost accounting the invariant checks against (sum of what users put in, etc.)
    uint256 public ghost_depositedSum;
    uint256 public ghost_withdrawnSum;

    modifier useActor(uint256 seed) {
        currentActor = actors[seed % actors.length];
        vm.startPrank(currentActor);
        _;
        vm.stopPrank();
    }

    // constructor(Target _target) { target = _target; }

    // Wrap each entry point. Bound fuzzed values to realistic ranges.
    function deposit(uint256 actorSeed, uint256 amount) external useActor(actorSeed) {
        amount = bound(amount, 0, 100 ether);
        vm.deal(currentActor, amount);
        // try target.deposit{value: amount}() { ghost_depositedSum += amount; } catch {}
    }

    function withdraw(uint256 actorSeed, uint256 amount) external useActor(actorSeed) {
        // amount = bound(amount, 0, target.balanceOf(currentActor));
        // try target.withdraw(amount) { ghost_withdrawnSum += amount; } catch {}
    }
}

contract InvariantTest is StdInvariant, Test {
    Handler handler;
    // Target target;

    function setUp() public {
        // target = new Target(...);
        // handler = new Handler(target);
        handler = new Handler();
        targetContract(address(handler)); // fuzz only through the handler
    }

    // ---- INVARIANTS: each must hold after every fuzzed call sequence ----

    /// @dev Solvency: contract must always hold at least what it owes users.
    function invariant_solvency() public view {
        // assertGe(address(target).balance, target.totalObligations(),
        //          "INVARIANT: contract cannot cover user obligations");
    }

    /// @dev Conservation: users can never withdraw more than was deposited.
    function invariant_noValueCreation() public view {
        assertLe(
            handler.ghost_withdrawnSum(),
            handler.ghost_depositedSum(),
            "INVARIANT: more value left than entered"
        );
    }

    // Add one invariant_* per core protocol rule from step 1 of the workflow.
}
