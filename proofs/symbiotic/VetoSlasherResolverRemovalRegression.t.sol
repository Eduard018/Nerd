// SPDX-License-Identifier: MIT
pragma solidity ^0.8.25;

import {VetoSlasherTest} from "./slasher/VetoSlasher.t.sol";
import {IVetoSlasher} from "../src/interfaces/slasher/IVetoSlasher.sol";
import {Subnetwork} from "../src/contracts/libraries/Subnetwork.sol";

/// @dev Regression hypothesis: removing a resolver may leave a one-timestamp
///      capture window in which the old resolver is recorded at capture time,
///      the current resolver is zero, veto is unavailable, and middleware can
///      execute the slash immediately. This test uses the upstream full fixture.
contract VetoSlasherResolverRemovalRegressionTest is VetoSlasherTest {
    using Subnetwork for address;

    function test_ResolverRemovalMakesVetoUnavailableWhileSlashStillExecutes() public {
        uint256 start = _bootstrapSlashEnvironment(1 days);

        // Install the original resolver immediately.
        _setResolver(alice, 0, alice, "");

        uint48 epochDuration = vault.epochDuration();
        uint48 removalActivation = uint48(vault.currentEpochStart() + slasher.resolverSetEpochsDelay() * epochDuration);

        // Schedule resolver removal. It takes effect at the delayed checkpoint.
        _setResolver(alice, 0, address(0), "");

        // Cross the checkpoint boundary by one second.
        vm.warp(uint256(removalActivation) + 1);

        bytes32 subnetwork = alice.subnetwork(0);
        uint48 captureTimestamp = removalActivation - 1;

        assertEq(slasher.resolverAt(subnetwork, captureTimestamp, ""), alice, "capture-time resolver should be old resolver");
        assertEq(slasher.resolver(subnetwork, ""), address(0), "current resolver should be removed");
        assertGt(block.timestamp, start);

        // A fresh slash request just before the removal checkpoint remains within
        // the valid capture window, but its veto deadline is still in the future.
        uint256 slashIndex = _requestSlash(alice, alice, alice, 10, captureTimestamp, "");

        // The former resolver cannot veto because current resolver is now zero.
        vm.expectRevert(IVetoSlasher.NoResolver.selector);
        _vetoSlash(alice, slashIndex, "");

        // Yet executeSlash skips the veto-period guard when current resolver is zero.
        uint256 slashed = _executeSlash(alice, slashIndex, "");
        assertGt(slashed, 0, "slash should execute despite unavailable veto");
        assertEq(slasher.cumulativeSlash(subnetwork, alice), slashed);
    }
}
