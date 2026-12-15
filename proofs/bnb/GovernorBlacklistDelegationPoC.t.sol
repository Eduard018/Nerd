// SPDX-License-Identifier: MIT
pragma solidity ^0.8.17;

import "forge-std/Test.sol";
import "./utils/Deployer.sol";

/// @dev Fork-only regression PoC: Governor blocks the blacklisted token owner,
///      but GovToken delegation is not checked against that blacklist. The
///      clean delegatee can still exercise the blacklisted owner's voting power.
contract GovernorBlacklistDelegationPoC is Deployer {
    address private constant GOVERNOR_PROTECTOR = 0x08E68Ec70FA3b629784fDB28887e206ce8561E08;

    function setUp() public {
        vm.mockCall(address(0x66), bytes(""), hex"01");
    }

    function testBlacklistedHolderCanVoteThroughCleanDelegatee() public {
        (address validator,,,) = _createValidator(2_000 ether);

        // A separate, unblacklisted proposer creates a valid active proposal.
        address proposer = _getNextUserAddress();
        vm.deal(proposer, 20_000_000 ether);
        vm.startPrank(proposer);
        stakeHub.delegate{value: 10_000_000 ether}(validator, false);
        govToken.delegate(proposer);
        vm.stopPrank();

        // The soon-to-be-blacklisted holder acquires real govBNB voting power.
        address holder = _getNextUserAddress();
        address cleanDelegatee = _getNextUserAddress();
        vm.deal(holder, 200_000 ether);
        vm.prank(holder);
        stakeHub.delegate{value: 100_000 ether}(validator, false);
        uint256 holderBalance = govToken.balanceOf(holder);
        assertGt(holderBalance, 0, "holder must receive govBNB");

        // Emergency blacklist is applied to the actual token holder.
        vm.prank(GOVERNOR_PROTECTOR);
        governor.addToBlackList(holder);
        assertTrue(governor.blackList(holder), "holder must be blacklisted");

        // The blacklisted holder can still delegate their complete voting power
        // because GovToken.delegate has no Governor blacklist check.
        vm.prank(holder);
        govToken.delegate(cleanDelegatee);
        assertEq(govToken.getVotes(cleanDelegatee), holderBalance, "delegated votes remain live");

        address[] memory targets = new address[](1);
        targets[0] = GOV_HUB_ADDR;
        uint256[] memory values = new uint256[](1);
        bytes[] memory calldatas = new bytes[](1);
        string memory description = "blacklisted delegator vote bypass";

        vm.roll(block.number + 1);
        vm.prank(proposer);
        uint256 proposalId = governor.propose(targets, values, calldatas, description);

        vm.roll(block.number + 1);
        vm.warp(block.timestamp + 3);

        // Baseline: the blacklisted holder cannot cast directly.
        vm.prank(holder);
        vm.expectRevert(BSCGovernor.InBlackList.selector);
        governor.castVote(proposalId, 1);

        // Impact: a clean delegatee casts a vote weighted by the blacklisted
        // holder's full delegated balance.
        vm.prank(cleanDelegatee);
        uint256 countedWeight = governor.castVote(proposalId, 1);
        assertEq(countedWeight, holderBalance, "blacklisted holder's votes were counted");
        assertTrue(governor.hasVoted(proposalId, cleanDelegatee), "clean delegatee's ballot was recorded");
    }

    function testBlacklistedHolderCanProposeThroughCleanDelegatee() public {
        (address validator,,,) = _createValidator(2_000 ether);

        // Bootstrap proposal eligibility through a separate clean staker.
        address bootstrapper = _getNextUserAddress();
        vm.deal(bootstrapper, 20_000_000 ether);
        vm.startPrank(bootstrapper);
        stakeHub.delegate{value: 10_000_000 ether}(validator, false);
        govToken.delegate(bootstrapper);
        vm.stopPrank();

        // Holder's own stake is enough to clear the proposal threshold.
        address holder = _getNextUserAddress();
        address cleanDelegatee = _getNextUserAddress();
        vm.deal(holder, 200_000 ether);
        vm.prank(holder);
        stakeHub.delegate{value: 100_000 ether}(validator, false);
        uint256 holderBalance = govToken.balanceOf(holder);
        assertGt(holderBalance, governor.proposalThreshold(), "stake must clear proposal threshold");

        // Apply the governance freeze first.
        vm.prank(GOVERNOR_PROTECTOR);
        governor.addToBlackList(holder);
        assertTrue(governor.blackList(holder), "holder must be blacklisted");

        // Despite the freeze, the holder can still move its voting power to a clean EOA.
        vm.prank(holder);
        govToken.delegate(cleanDelegatee);
        assertEq(govToken.getVotes(cleanDelegatee), holderBalance, "delegated power should remain available");

        address[] memory targets = new address[](1);
        targets[0] = GOV_HUB_ADDR;
        uint256[] memory values = new uint256[](1);
        bytes[] memory calldatas = new bytes[](1);
        string memory description = "blacklisted holder proposal via clean delegate";

        vm.roll(block.number + 1);
        vm.prank(cleanDelegatee);
        uint256 proposalId = governor.propose(targets, values, calldatas, description);

        vm.roll(block.number + 1);
        vm.warp(block.timestamp + 3);

        vm.prank(cleanDelegatee);
        uint256 countedWeight = governor.castVote(proposalId, 1);
        assertEq(countedWeight, holderBalance, "blacklisted holder's voting power counted");
        assertTrue(governor.hasVoted(proposalId, cleanDelegatee), "delegated proposer cast the vote");
    }


    function testBlacklistedHolderCanExecuteStakeHubParameterChangeThroughDelegatee() public {
        (address validator,,,) = _createValidator(2_000 ether);

        // Harness-only timing adjustment: keep the real vote/proposal path, but
        // shorten protocol parameters so the fork test does not roll millions
        // of BSC blocks and depend on a remote EIP-2935 history trie.
        vm.prank(GOV_HUB_ADDR);
        governor.updateParam("votingDelay", abi.encode(uint256(1)));
        vm.prank(GOV_HUB_ADDR);
        governor.updateParam("votingPeriod", abi.encode(uint256(10)));
        vm.prank(GOV_HUB_ADDR);
        governor.updateParam("minPeriodAfterQuorum", abi.encodePacked(uint64(1)));

        address holder = _getNextUserAddress();
        address cleanDelegatee = _getNextUserAddress();

        // Size the holder's delegation so it clears the live proposal threshold
        // and quorum even after its stake is included in totalSupply.
        uint256 quorumBefore = governor.quorumVotes();
        uint256 proposalThreshold = governor.proposalThreshold();
        uint256 stakeAmount = quorumBefore * 3 + proposalThreshold * 2 + 1 ether;
        vm.deal(holder, stakeAmount + 1 ether);

        vm.prank(holder);
        stakeHub.delegate{value: stakeAmount}(validator, false);
        uint256 holderBalance = govToken.balanceOf(holder);
        assertGt(holderBalance, proposalThreshold, "holder stake must exceed proposal threshold");

        vm.prank(GOVERNOR_PROTECTOR);
        governor.addToBlackList(holder);
        assertTrue(governor.blackList(holder), "holder must be blacklisted");

        // The non-transferable GovToken cannot be moved to the clean account,
        // but its voting power can still be delegated after the blacklist.
        vm.expectRevert();
        vm.prank(holder);
        govToken.transfer(cleanDelegatee, holderBalance);

        vm.prank(holder);
        govToken.delegate(cleanDelegatee);
        assertEq(govToken.getVotes(cleanDelegatee), holderBalance, "delegatee must receive holder's voting power");

        uint256 oldMaxElected = stakeHub.maxElectedValidators();
        assertGt(oldMaxElected, 1, "fork should begin with more than one elected validator");
        uint256 newMaxElected = 1;

        address[] memory targets = new address[](1);
        targets[0] = GOV_HUB_ADDR;
        uint256[] memory values = new uint256[](1);
        bytes[] memory calldatas = new bytes[](1);
        calldatas[0] = abi.encodeWithSignature(
            "updateParam(string,bytes,address)",
            "maxElectedValidators",
            abi.encode(newMaxElected),
            STAKE_HUB_ADDR
        );
        string memory description = "change StakeHub parameter using blacklisted holder's delegated votes";

        // The clean delegatee now meets the proposal threshold.
        vm.roll(block.number + 1);
        vm.prank(cleanDelegatee);
        uint256 proposalId = governor.propose(targets, values, calldatas, description);

        // A direct ballot from the blacklisted token owner is rejected.
        vm.roll(block.number + 2);
        vm.warp(block.timestamp + 2);
        vm.prank(holder);
        vm.expectRevert(BSCGovernor.InBlackList.selector);
        governor.castVote(proposalId, 1);

        // The clean delegatee's ballot carries the blacklisted owner's full weight.
        vm.prank(cleanDelegatee);
        uint256 voteWeight = governor.castVote(proposalId, 1);
        assertEq(voteWeight, holderBalance, "blacklisted holder's votes counted through delegatee");

        // Finish voting, queue through the timelock, and execute on the fork.
        uint256 deadline = governor.proposalDeadline(proposalId);
        vm.roll(deadline + 1);
        vm.warp(block.timestamp + 10 days);
        governor.queue(proposalId);
        vm.warp(block.timestamp + 102 days);
        governor.execute(proposalId);

        assertEq(
            stakeHub.maxElectedValidators(),
            newMaxElected,
            "validator election limit changed using blacklisted holder's delegated voting power"
        );
    }


    function testBlacklistDoesNotRevokeDelegationCreatedBeforeBlacklist() public {
        (address validator,,,) = _createValidator(2_000 ether);

        address proposer = _getNextUserAddress();
        vm.deal(proposer, 20_000_000 ether);
        vm.startPrank(proposer);
        stakeHub.delegate{value: 10_000_000 ether}(validator, false);
        govToken.delegate(proposer);
        vm.stopPrank();

        address holder = _getNextUserAddress();
        address cleanDelegatee = _getNextUserAddress();
        vm.deal(holder, 200_000 ether);
        vm.prank(holder);
        stakeHub.delegate{value: 100_000 ether}(validator, false);
        uint256 holderBalance = govToken.balanceOf(holder);

        // Delegate while not blacklisted, then apply the governance freeze.
        vm.prank(holder);
        govToken.delegate(cleanDelegatee);
        assertEq(govToken.getVotes(cleanDelegatee), holderBalance);
        vm.prank(GOVERNOR_PROTECTOR);
        governor.addToBlackList(holder);

        address[] memory targets = new address[](1);
        targets[0] = GOV_HUB_ADDR;
        uint256[] memory values = new uint256[](1);
        bytes[] memory calldatas = new bytes[](1);
        vm.roll(block.number + 1);
        vm.prank(proposer);
        uint256 proposalId = governor.propose(targets, values, calldatas, "pre-existing delegated votes survive blacklist");

        vm.roll(block.number + 2);
        vm.warp(block.timestamp + 2);
        vm.prank(holder);
        vm.expectRevert(BSCGovernor.InBlackList.selector);
        governor.castVote(proposalId, 1);

        vm.prank(cleanDelegatee);
        uint256 counted = governor.castVote(proposalId, 1);
        assertEq(counted, holderBalance, "pre-blacklist delegated voting power remains active");
    }

}
