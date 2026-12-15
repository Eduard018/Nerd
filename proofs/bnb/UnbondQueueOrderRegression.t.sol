// SPDX-License-Identifier: MIT
pragma solidity 0.8.17;

import "forge-std/Test.sol";
import {StakeCredit} from "../contracts/StakeCredit.sol";
import {IStakeHub} from "../contracts/interface/0.8.x/IStakeHub.sol";

/// @dev Executes the pinned production StakeCredit implementation with only StakeHub's
///      system-address responses mocked. No BSC RPC or live contract is contacted.
contract UnbondQueueOrderRegressionTest is Test {
    address constant HUB = 0x0000000000000000000000000000000000002002;
    address constant VALIDATOR = address(0xBEEF);
    address constant DELEGATOR = address(0xD00D);
    StakeCredit credit;

    function setUp() public {
        vm.deal(HUB, 1_000 ether);
        vm.mockCall(HUB, abi.encodeWithSelector(IStakeHub.LOCK_AMOUNT.selector), abi.encode(1 ether));
        vm.mockCall(HUB, abi.encodeWithSelector(IStakeHub.DEAD_ADDRESS.selector), abi.encode(address(0xDEAD)));
        vm.mockCall(HUB, abi.encodeWithSelector(IStakeHub.transferGasLimit.selector), abi.encode(uint256(100_000)));

        credit = new StakeCredit();
        vm.prank(HUB);
        credit.initialize{value: 11 ether}(VALIDATOR, "REGRESSION");

        vm.prank(HUB);
        credit.delegate{value: 100 ether}(DELEGATOR);
    }

    function testLaterMaturedRequestIsBlockedByEarlierUnmaturedRequest() public {
        // Request 1 captures the old 30-day period.
        vm.mockCall(HUB, abi.encodeWithSelector(IStakeHub.unbondPeriod.selector), abi.encode(uint256(30 days)));
        vm.prank(HUB);
        credit.undelegate(DELEGATOR, 40 ether);
        uint256 firstUnlock = credit.unbondRequest(DELEGATOR, 0).unlockTime;

        // Governance changes the period; request 2 captures 3 days.
        vm.mockCall(HUB, abi.encodeWithSelector(IStakeHub.unbondPeriod.selector), abi.encode(uint256(3 days)));
        vm.prank(HUB);
        credit.undelegate(DELEGATOR, 60 ether);
        uint256 secondUnlock = credit.unbondRequest(DELEGATOR, 1).unlockTime;

        assertGt(firstUnlock, secondUnlock, "expected later request to mature first");

        vm.warp(secondUnlock + 1);
        assertTrue(block.timestamp < firstUnlock, "first request should remain locked");
        assertEq(credit.claimableUnbondRequest(DELEGATOR), 0, "FIFO view blocks matured second request");
        assertEq(credit.pendingUnbondRequest(DELEGATOR), 2);

        vm.expectRevert(StakeCredit.NoClaimableUnbondRequest.selector);
        vm.prank(HUB);
        credit.claim(payable(DELEGATOR), 0);

        // Once request 1 matures, both can be claimed together.
        vm.warp(firstUnlock + 1);
        assertEq(credit.claimableUnbondRequest(DELEGATOR), 2);
        uint256 beforeBalance = DELEGATOR.balance;
        vm.prank(HUB);
        uint256 paid = credit.claim(payable(DELEGATOR), 0);
        assertEq(paid, 100 ether);
        assertEq(DELEGATOR.balance - beforeBalance, 100 ether);
        assertEq(credit.pendingUnbondRequest(DELEGATOR), 0);
    }
}
