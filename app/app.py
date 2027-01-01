import logging
import random
import time

from flask import Flask, Response, g, jsonify, request
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("shop-app")

app = Flask(__name__)
REQUESTS = Counter("app_requests_total", "Total requests", ["path", "status"])
LATENCY = Histogram("app_request_seconds", "Request duration in seconds", ["path"])


@app.before_request
def start_timer():
    g.start = time.time()


@app.after_request
def record(response):
    if request.path != "/metrics":
        path = request.url_rule.rule if request.url_rule else "unknown"
        duration = time.time() - g.start
        REQUESTS.labels(path, response.status_code).inc()
        LATENCY.labels(path).observe(duration)
        log.info("path=%s status=%s duration=%.3f", path, response.status_code, duration)
    return response


@app.get("/")
def home():
    return jsonify(message="App is running")


@app.get("/slow")
def slow():
    time.sleep(random.uniform(0.5, 2))
    return jsonify(message="Slow response")


@app.get("/error")
def error():
    log.error("Simulated failure")
    return jsonify(message="Something failed"), 500


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
