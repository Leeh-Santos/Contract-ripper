// SPDX-License-Identifier: MIT
pragma solidity ^0.8.13;

// Echidna PROPERTY template for the detection-agent.
// Copy to targets/<name>/test/Echidna_<area>.sol and fill the TODOs.
//
// Echidna deploys THIS contract and fuzzes its public/external functions, checking every
// echidna_* view after each call. Each echidna_* returns TRUE while its invariant holds;
// Echidna tries to find a call sequence that makes one return FALSE (or revert).
//
// Run via: bash scripts/fuzz.sh targets/<name>
//   (internally: echidna targets/<name>/test/Echidna_<area>.sol
//                  --contract EchidnaProperties --config echidna.config.yaml)
//
// Echidna acts AS this contract, so deploy the target here and drive it. For attacks that
// need multiple distinct EOAs, deploy helper actor contracts in the constructor.

// import "../src/<Target>.sol";

contract EchidnaProperties {
    // Target target;

    // Ghost accounting maintained by the wrapper functions below.
    uint256 internal depositedSum;
    uint256 internal withdrawnSum;

    constructor() payable {
        // target = new Target(...);
    }

    // ---- Fuzzed actions: wrap entry points, keep ghost accounting ----
    function deposit(uint256 amount) public payable {
        // amount = amount % 100 ether;
        // try target.deposit{value: amount}() { depositedSum += amount; } catch {}
    }

    function withdraw(uint256 amount) public {
        // try target.withdraw(amount) { withdrawnSum += amount; } catch {}
    }

    // ---- PROPERTIES: must stay true forever ----

    /// @dev Conservation of value.
    function echidna_no_value_creation() public view returns (bool) {
        return withdrawnSum <= depositedSum;
    }

    /// @dev Solvency.
    function echidna_solvent() public view returns (bool) {
        // return address(target).balance >= target.totalObligations();
        return true; // TODO
    }

    receive() external payable {}
}
