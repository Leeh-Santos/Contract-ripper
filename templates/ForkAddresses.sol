// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// @title Well-known mainnet addresses per chain, for fork-economic fuzzing.
/// @notice CONVENIENCE DEFAULTS ONLY. They are resolved by `block.chainid` after the
///         fork, so you don't hand-type them — but you MUST confirm each one has code at
///         YOUR fork block (the harness asserts `addr.code.length > 0` for every address
///         it actually uses, so a wrong/zero entry fails loudly instead of silently).
///         `address(0)` = not wired for that chain; fill it in for your target.
library ForkAddresses {
    struct Chain {
        string  name;
        address weth;          // canonical wrapped-native (WETH/WBNB/WMATIC-wrapped-eth)
        address aaveV3Pool;    // Aave V3 Pool — flashLoanSimple(asset, amount)
        address balancerVault; // Balancer V2 Vault — fee-free flashLoan (best for fuzzing)
        address uniV2Router;   // Uniswap/Pancake V2 router — swap to skew a spot price
        address uniV3Router;   // Uniswap V3 SwapRouter
        address uniV3Factory;  // Uniswap V3 factory
    }

    function forChain(uint256 id) internal pure returns (Chain memory) {
        if (id == 1) {        // Ethereum
            return Chain("ethereum",
                0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2,
                0x87870Bca3F3fD6335C3F4ce8392D69350B4fA4E2,
                0xBA12222222228d8Ba445958a75a0704d566BF2C8,
                0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D,
                0xE592427A0AEce92De3Edee1F18E0157C05861564,
                0x1F98431c8aD98523631AE4a59f267346ea31F984);
        } else if (id == 42161) {   // Arbitrum One
            return Chain("arbitrum",
                0x82aF49447D8a07e3bd95BD0d56f35241523fBab1,
                0x794a61358D6845594F94dc1DB02A252b5b4814aD,
                0xBA12222222228d8Ba445958a75a0704d566BF2C8,
                address(0),
                0xE592427A0AEce92De3Edee1F18E0157C05861564,
                0x1F98431c8aD98523631AE4a59f267346ea31F984);
        } else if (id == 10) {      // Optimism
            return Chain("optimism",
                0x4200000000000000000000000000000000000006,
                0x794a61358D6845594F94dc1DB02A252b5b4814aD,
                0xBA12222222228d8Ba445958a75a0704d566BF2C8,
                address(0),
                0xE592427A0AEce92De3Edee1F18E0157C05861564,
                0x1F98431c8aD98523631AE4a59f267346ea31F984);
        } else if (id == 8453) {    // Base
            return Chain("base",
                0x4200000000000000000000000000000000000006,
                0xA238Dd80C259a72e81d7e4664a9801593F98d1c5,
                0xBA12222222228d8Ba445958a75a0704d566BF2C8,
                address(0),
                address(0),   // Base SwapRouter02 differs — fill if you need Uni V3 here
                address(0));
        } else if (id == 137) {     // Polygon PoS
            return Chain("polygon",
                0x7ceB23fD6bC0adD59E62ac25578270cFf1b9f619, // WETH (not WMATIC)
                0x794a61358D6845594F94dc1DB02A252b5b4814aD,
                0xBA12222222228d8Ba445958a75a0704d566BF2C8,
                address(0),
                0xE592427A0AEce92De3Edee1F18E0157C05861564,
                0x1F98431c8aD98523631AE4a59f267346ea31F984);
        } else if (id == 56) {      // BNB Chain
            return Chain("bsc",
                0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c, // WBNB
                0x6807dc923806fE8Fd134338EABCA509979a7e0cB, // Aave V3 Pool
                address(0),                                  // Balancer not canonical
                0x10ED43C718714eb63d5aA57B78B54704E256024E, // PancakeSwap V2 router
                address(0),
                address(0));
        }
        return Chain("unknown", address(0), address(0), address(0),
                     address(0), address(0), address(0));
    }
}
