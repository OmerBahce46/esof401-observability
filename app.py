import json
import logging
import time
from datetime import datetime, timezone
from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

class JsonFormatter(logging.Formatter):
    def format(self, record):
        log_record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "service": "esof401-api",
            "student": "Omer Bahce",
            "message": record.getMessage(),
        }
        return json.dumps(log_record)

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())
logger = logging.getLogger("esof401-logger")
logger.setLevel(logging.INFO)
logger.handlers = [handler]

app = FastAPI(title="ESOF401 Observability API")

REQUEST_COUNT = Counter(
    "esof401_http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "esof401_http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["endpoint"],
)

@app.get("/")
def root():
    start = time.time()
    logger.info("Root endpoint accessed successfully")
    REQUEST_COUNT.labels(method="GET", endpoint="/", status="200").inc()
    REQUEST_LATENCY.labels(endpoint="/").observe(time.time() - start)
    return {"service": "esof401-api", "status": "ok"}

@app.get("/health")
def health():
    start = time.time()
    logger.info("Health check passed")
    REQUEST_COUNT.labels(method="GET", endpoint="/health", status="200").inc()
    REQUEST_LATENCY.labels(endpoint="/health").observe(time.time() - start)
    return {"status": "healthy"}

@app.get("/warning")
def trigger_warning():
    start = time.time()
    logger.warning("Simulated high latency or threshold warning")
    REQUEST_COUNT.labels(method="GET", endpoint="/warning", status="200").inc()
    REQUEST_LATENCY.labels(endpoint="/warning").observe(time.time() - start)
    return {"status": "warning", "detail": "Simulated warning logged"}

@app.get("/error")
def trigger_error():
    start = time.time()
    logger.error("Simulated 500 server error triggered")
    REQUEST_COUNT.labels(method="GET", endpoint="/error", status="500").inc()
    REQUEST_LATENCY.labels(endpoint="/error").observe(time.time() - start)
    return Response(content='{"detail": "Simulated server error"}', status_code=500, media_type="application/json")

@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)