from pathlib import Path
p = Path("monad-wireauth/src/session/replay_filter.rs")
s = p.read_text()
needle = "\\n    proptest! {"
test = r"""
    #[test]
    fn test_nonce_max_replay_bypass() {
        let mut filter = ReplayFilter::new();
        let nonce = u64::MAX;

        assert!(filter.check(nonce).is_ok(), "first authenticated packet should pass");
        filter.update(nonce);

        // A replay of the exact same nonce must be rejected.
        // Current implementation saturates next at u64::MAX, so this assertion
        // exposes the defect: check() accepts the duplicate again.
        assert!(
            filter.check(nonce).is_err(),
            "SECURITY REGRESSION: duplicate u64::MAX nonce was accepted"
        );
    }

"""
if needle not in s:
    raise SystemExit("insertion point not found")
p.write_text(s.replace(needle, "\\n" + test + "    proptest! {", 1))
