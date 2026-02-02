"""Simple, thread-safe exponential backoff brute-force preventor.

Store attempts in-memory keyed by an identifier (e.g., username:deviceid).
This is intentionally minimal — swap with a persistent store for production.
"""
import time
from threading import Lock


class BackoffPreventor:
    def __init__(self, base: float = 1.0, factor: float = 2.0, max_backoff: float = 600.0):
        """base: initial backoff seconds, factor: exponential multiplier, max_backoff: cap seconds."""
        self.base = base
        self.factor = factor
        self.max_backoff = max_backoff
        self.attempts = {}  # key -> {"count": int, "until": float}
        self.lock = Lock()

    def is_allowed(self, key: str):
        """Return (allowed: bool, retry_after_seconds: float)."""
        now = time.time()
        with self.lock:
            entry = self.attempts.get(key)
            if not entry:
                return True, 0.0
            until = entry.get("until", 0.0)
            if now >= until:
                return True, 0.0
            return False, until - now

    def record_failure(self, key: str) -> float:
        """Record a failed attempt and return the backoff seconds applied."""
        now = time.time()
        with self.lock:
            entry = self.attempts.get(key)
            if not entry or now >= entry.get("until", 0.0):
                count = 1
            else:
                count = entry["count"] + 1

            backoff = min(self.base * (self.factor ** (count - 1)), self.max_backoff)
            until = now + backoff
            self.attempts[key] = {"count": count, "until": until}
            return backoff

    def reset(self, key: str) -> None:
        """Clear stored attempts for a key (call on successful auth)."""
        with self.lock:
            if key in self.attempts:
                del self.attempts[key]
