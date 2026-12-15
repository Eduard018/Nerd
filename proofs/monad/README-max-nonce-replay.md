This proof workflow clones category-labs/monad-bft at df4e450d230c2073c6f05675d93e5d804efb8ed5, injects a Rust regression assertion into the real ReplayFilter test module, and runs `cargo test -p monad-wireauth test_nonce_max_replay_bypass`. The test is expected to fail against the vulnerable implementation because a duplicate u64::MAX nonce is accepted.
The injected assertion checks that the exact same maximum nonce cannot pass twice.

Workflow updated to initialize upstream submodules before running the test.
