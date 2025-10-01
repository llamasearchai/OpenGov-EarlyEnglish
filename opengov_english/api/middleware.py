import time
from typing import Callable

from fastapi import Request, Response
from fastapi.responses import JSONResponse


class RateLimiter:
    """
    Simple per-IP token bucket (demo).
    rate: tokens per period; period: seconds; capacity: bucket size.
    """

    def __init__(self, rate: int = 10, period: int = 60, capacity: int = 10):
        self.rate = rate
        self.period = period
        self.capacity = capacity
        self.buckets: dict[str, dict[str, float]] = {}

    def allow(self, key: str) -> bool:
        now = time.time()
        b = self.buckets.get(key, {"tokens": self.capacity, "ts": now})
        elapsed = now - b["ts"]
        refill = (elapsed / self.period) * self.rate
        b["tokens"] = min(self.capacity, b["tokens"] + refill)
        b["ts"] = now
        if b["tokens"] >= 1:
            b["tokens"] -= 1
            self.buckets[key] = b
            return True
        self.buckets[key] = b
        return False


limiter = RateLimiter(rate=60, period=60, capacity=60)


async def rate_limit(request: Request, call_next: Callable) -> Response:
    client_ip = request.client.host if request.client else "unknown"
    if not limiter.allow(client_ip):
        return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})
    return await call_next(request)
