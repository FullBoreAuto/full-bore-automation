"""Reference pattern: Bounded 3-strike attempt circuit breaker with state fingerprinting."""
import hashlib

class AttemptCircuitBreaker:
    def __init__(self, max_attempts: int = 3):
        self.max_attempts = max_attempts
        self.seen_hashes: set[str] = set()
        self.failures = 0

    def record_attempt(self, diff_payload: str, passed: bool) -> str:
        if passed:
            self.failures = 0
            return "COMMIT"
        fp = hashlib.sha256(diff_payload.encode("utf-8")).hexdigest()[:12]
        if fp in self.seen_hashes:
            return "ESCALATE_DUPLICATE_FIX"
        self.seen_hashes.add(fp)
        self.failures += 1
        return "ESCALATE_3_STRIKE" if self.failures >= self.max_attempts else "RETRY_WORKER"

if __name__ == "__main__":
    cb = AttemptCircuitBreaker()
    print(cb.record_attempt("patch_v1", False), cb.record_attempt("patch_v1", False))
