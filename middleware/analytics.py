import time
from typing import Callable

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from analytics.service import analytics_service


class AnalyticsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: Callable[[Request], Response]) -> Response:
        start = time.perf_counter()
        response = await call_next(request)
        duration_ms = (time.perf_counter() - start) * 1000
        endpoint = f"{request.method} {request.url.path}"
        analytics_service.record(endpoint=endpoint, status_code=response.status_code, duration_ms=duration_ms)
        return response


