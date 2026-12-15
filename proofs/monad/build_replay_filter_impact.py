#!/usr/bin/env python3
"""Build a dependency-free runtime harness around the pinned upstream ReplayFilter source."""
from pathlib import Path
import sys

source_path = Path(sys.argv[1])
out_path = Path(sys.argv[2])
source = source_path.read_text()
marker = "#[cfg(test)]\nmod tests {"
if marker not in source:
    raise SystemExit("Could not locate upstream unit-test boundary")
core = source.split(marker, 1)[0]

harness = r'''
#[derive(Debug, PartialEq, Eq)]
enum SessionError {
    NonceOutsideWindow { counter: u64, next: u64 },
    NonceDuplicate { counter: u64 },
}

mod replay_filter {
''' + core + r'''
}

#[cfg(test)]
mod impact_tests {
    use super::{replay_filter::ReplayFilter, SessionError};

    #[test]
    fn ordinary_nonce_duplicate_is_rejected_as_control() {
        let mut filter = ReplayFilter::new();
        assert!(filter.check(7).is_ok());
        filter.update(7);
        assert!(matches!(
            filter.check(7),
            Err(SessionError::NonceDuplicate { counter: 7 })
        ));
    }

    #[test]
    fn max_nonce_is_accepted_more_than_once() {
        let mut filter = ReplayFilter::new();
        let nonce = u64::MAX;

        assert!(filter.check(nonce).is_ok(), "first packet should be accepted");
        filter.update(nonce);
        assert!(
            filter.check(nonce).is_ok(),
            "REPRODUCED: duplicate u64::MAX packet passes replay check"
        );
        filter.update(nonce);
    }

    #[test]
    fn max_nonce_poisoning_rejects_subsequent_legitimate_sequence() {
        let mut filter = ReplayFilter::new();
        assert!(filter.check(u64::MAX).is_ok());
        filter.update(u64::MAX);

        assert!(matches!(
            filter.check(0),
            Err(SessionError::NonceOutsideWindow { counter: 0, next: u64::MAX })
        ));
    }
}
'''
out_path.write_text(harness)
print(f"Generated runtime harness from {source_path}")
