import asyncio
import signal
from contextlib import asynccontextmanager

from fastapi import FastAPI
from prometheus_client import Counter, Histogram

from app.core.config import settings
from app.core.logging_config import setup_logging
from app.core.middleware import CorrelationIdMiddleware
from app.api.routes import health
from app.messaging.rabbitmq import get_connection, consume_user_created, consume_order_created
from app.messaging.consumer import handle_user_created, handle_order_created

setup_logging(settings.log_level)

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP requests", ["method", "endpoint"])
REQUEST_LATENCY = Histogram("http_request_duration_seconds", "HTTP request latency", ["method", "endpoint"])


async def run_consumers():
    conn = await get_connection()
    ch1 = await conn.channel()
    ch2 = await conn.channel()
    await consume_user_created(ch1, handle_user_created)
    await consume_order_created(ch2, handle_order_created)
    await asyncio.Event().wait()


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(run_consumers())
    yield
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass


app = FastAPI(title="Notification Service", version="1.0.0", lifespan=lifespan)
app.add_middleware(CorrelationIdMiddleware)

app.include_router(health.router)


@app.get("/metrics")
async def metrics():
    from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
    from starlette.responses import Response
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)


def handle_sigterm(signum, frame):
    raise SystemExit(0)


signal.signal(signal.SIGTERM, handle_sigterm)
