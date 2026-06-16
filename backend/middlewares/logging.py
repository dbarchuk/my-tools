import time

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

from backend.logger import logger

COLORS = {
    "method": "\033[35m",
    "path": "\033[36m",
    "code_2xx": "\033[32m",
    "code_3xx": "\033[34m",
    "code_4xx": "\033[33m",
    "code_5xx": "\033[31m",
    "reset": "\033[0m",
}


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        start = time.monotonic()
        response = await call_next(request)
        duration = time.monotonic() - start

        status = response.status_code
        if status >= 500:
            code_color = COLORS["code_5xx"]
        elif status >= 400:
            code_color = COLORS["code_4xx"]
        elif status >= 300:
            code_color = COLORS["code_3xx"]
        else:
            code_color = COLORS["code_2xx"]

        logger.info(
            f"{COLORS['method']}{request.method:<7}{COLORS['reset']}"
            f"{COLORS['path']}{request.url.path}{COLORS['reset']} "
            f"{code_color}{status}{COLORS['reset']} "
            f"{duration * 1000:.0f}ms"
        )
        return response
