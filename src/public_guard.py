import os
import time
import asyncio

from collections import deque
from threading import Lock
from fastapi.responses import JSONResponse


# Request limits per minute and maximum body sizes

LIMITS = {

    "/api/chat": (8, 128 * 1024),

    "/api/stt": (4, 8 * 1024 * 1024),

    "/api/tts": (8, 64 * 1024),

    "/api/eligibility": (30, 32 * 1024),

    "/api/checklist-pdf": (10, 64 * 1024)

}

AI_ROUTES = {

    "/api/chat",

    "/api/stt",

    "/api/tts"

}


class PublicUsageGuard:

    def __init__(self, app):

        self.app = app

        self.requests = {
            path: deque()
            for path in LIMITS
        }

        self.daily_requests = deque()

        self.active = 0

        self.lock = Lock()


    def allow_request(self, path):

        now = time.monotonic()

        with self.lock:

            recent = self.requests[path]

            while recent and now - recent[0] >= 60:

                recent.popleft()

            while (
                self.daily_requests
                and now - self.daily_requests[0] >= 86400
            ):

                self.daily_requests.popleft()

            limit = LIMITS[path][0]

            if len(recent) >= limit:

                return False

            if self.active >= 4:

                return False

            if (
                path in AI_ROUTES
                and len(self.daily_requests) >= 80
            ):

                return False

            recent.append(now)

            if path in AI_ROUTES:

                self.daily_requests.append(now)

            self.active += 1

            return True


    async def read_body(self, receive, max_size):

        body = bytearray()

        while True:

            message = await receive()

            if message["type"] == "http.disconnect":

                return None

            chunk = message.get("body", b"")

            if len(body) + len(chunk) > max_size:

                raise ValueError("Request is too large.")

            body.extend(chunk)

            if not message.get("more_body", False):

                return bytes(body)


    async def __call__(self, scope, receive, send):

        if scope["type"] != "http":

            return await self.app(scope, receive, send)

        if os.getenv("JANSETU_PUBLIC_ACCESS") != "1":

            return await self.app(scope, receive, send)

        path = scope["path"].rstrip("/")

        if (
            scope["method"] != "POST"
            or path not in LIMITS
        ):

            return await self.app(scope, receive, send)

        if not self.allow_request(path):

            response = JSONResponse(
                {
                    "detail":
                    "Usage limit reached. Please try again later."
                },
                status_code=429
            )

            return await response(scope, receive, send)

        try:

            max_size = LIMITS[path][1]

            try:

                body = await asyncio.wait_for(
                    self.read_body(receive, max_size),
                    timeout=30
                )

            except ValueError:

                response = JSONResponse(
                    {"detail": "Request is too large."},
                    status_code=413
                )

                return await response(scope, receive, send)

            except asyncio.TimeoutError:

                response = JSONResponse(
                    {"detail": "Request timed out."},
                    status_code=408
                )

                return await response(scope, receive, send)

            if body is None:

                return

            received = False

            async def replay_receive():

                nonlocal received

                if not received:

                    received = True

                    return {
                        "type": "http.request",
                        "body": body,
                        "more_body": False
                    }

                return await receive()

            await self.app(scope, replay_receive, send)

        finally:

            with self.lock:

                self.active -= 1