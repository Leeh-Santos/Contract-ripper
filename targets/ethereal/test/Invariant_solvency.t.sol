// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "forge-std/Test.sol";
import "forge-std/StdInvariant.sol";
import "../src/ethereal.sol";

// Dynamic-fuzzing proof of C1. The detection-agent writes the protocol's solvency
// invariant; Foundry's invariant fuzzer fires random sequences of mint / redeem /
// withdrawFees and tries to break it. It does — automatically rediscovering the
// cross-asset fee-accounting drain, with no hand-written attack path.
//
// Invariant: native ETH held >= sum of ETH-backing owed to outstanding ETH gems.
// Run: bash scripts/fuzz.sh targets/ethereal   (or forge test --match-path this)

contract MockWstETH {
    mapping(address => uint256) public bal;
    receive() external payable { bal[msg.sender] += msg.value; }
    function balanceOf(address a) external view returns (uint256) { return bal[a]; }
    function transfer(address to, uint256 amt) external { require(bal[msg.sender] >= amt); bal[msg.sender] -= amt; bal[to] += amt; }
    function approve(address, uint256) external {}
    function transferFrom(address f, address t, uint256 amt) external returns (bool) { require(bal[f] >= amt); bal[f] -= amt; bal[t] += amt; return true; }
    function getStETHByWstETH(uint256 a) external pure returns (uint256) { return a; }
    function getWstETHByStETH(uint256 a) external pure returns (uint256) { return a; }
    function stEthPerToken() external pure returns (uint256) { return 1e18; }
}

contract Handler is Test {
    Ethereal public e;
    address public owner;
    uint256 public ethGemId;
    uint256 public wstGemId;
    uint256 public constant DENOM = 1 ether;

    uint256[] public ethTokens;              // outstanding ETH gems this handler holds
    uint256 public ghostEthOwed;             // Σ ETH backing owed on outstanding ETH gems

    constructor(Ethereal _e, address _owner, uint256 _ethGemId, uint256 _wstGemId) {
        e = _e; owner = _owner; ethGemId = _ethGemId; wstGemId = _wstGemId;
    }

    // The handler holds the gems it mints, so it must accept ERC721 safeMint/transfers
    // and ETH refunds from redemptions.
    function onERC721Received(address, address, uint256, bytes calldata) external pure returns (bytes4) {
        return this.onERC721Received.selector;
    }
    receive() external payable {}

    function mintEth(uint256) external {
        vm.deal(address(this), DENOM);
        try e.mint{value: DENOM}(ethGemId, address(this)) returns (uint256 id) {
            ethTokens.push(id);
            ghostEthOwed += DENOM;           // contract must keep DENOM ETH backing this gem
        } catch {}
    }

    // Arms the shared `fees` counter with wstETH-UNIT fees (the root cause).
    function armWstFees(uint256) external {
        vm.deal(address(this), DENOM);
        try e.mint{value: DENOM}(wstGemId, address(this)) returns (uint256 id) {
            try e.redeem(id) {} catch {}
        } catch {}
    }

    function redeemEth(uint256 seed) external {
        if (ethTokens.length == 0) return;
        uint256 i = seed % ethTokens.length;
        uint256 id = ethTokens[i];
        try e.redeem(id) {
            ghostEthOwed -= DENOM;
            ethTokens[i] = ethTokens[ethTokens.length - 1];
            ethTokens.pop();
        } catch {}
    }

    function withdrawFees(uint256) external {
        vm.prank(owner);
        try e.withdrawFees() {} catch {}
    }
}

contract InvariantSolvency is StdInvariant, Test {
    Ethereal public e;
    MockWstETH w;
    Handler public handler;
    address owner = makeAddr("owner");

    function setUp() public {
        vm.startPrank(owner);
        e = new Ethereal();
        w = new MockWstETH();
        e.setWstEth(address(w));
        uint256 cEth = e.createCollection("Eth", false, address(0), true, "eth://");
        uint256 cWst = e.createCollection("Wst", false, address(0), false, "wst://");
        uint256 g0 = e.createGem(cEth, 1 ether, 500, true);
        uint256 g1 = e.createGem(cWst, 1 ether, 500, true);
        vm.stopPrank();

        handler = new Handler(e, owner, g0, g1);
        targetContract(address(handler));
    }

    /// @dev SOLVENCY: the contract must always hold enough native ETH to cover the
    ///      backing owed to every outstanding ETH gem. Broken by withdrawFees() paying
    ///      wstETH-denominated fees out of the native-ETH pool.
    function invariant_ethSolvency() public view {
        assertGe(
            address(e).balance,
            handler.ghostEthOwed(),
            "INVARIANT BROKEN: native ETH held < ETH owed to outstanding ETH gems"
        );
    }
}
