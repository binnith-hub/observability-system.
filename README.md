# Observability System

Metrics, logs and traces for a small Flask app, running locally with Docker Compose.

## Components
| Tool | Purpose | URL |
|---|---|---|
| Flask app | Sample service with `/`, `/slow`, `/error`, `/metrics` | http://localhost:5000 |
| Prometheus | Collects metrics | http://localhost:9090 |
| Grafana | Dashboards and log search | http://localhost:3000 |
| Loki + Alloy | Stores and collects logs | port 3100 |
| Jaeger (OpenTelemetry) | Request traces | http://localhost:16686 |

## Run
    docker compose up -d --build

`docker-compose.override.yml` is loaded automatically and adds tracing, Jaeger, Loki and Alloy.

## Set up Grafana
1. Add a Prometheus data source: `http://prometheus:9090`
2. Add a Loki data source: `http://loki:3100`
3. Import the dashboard JSON file from this repo.

## Try it
Open `/slow` and `/error` a few times, then:
- Logs (Grafana Explore): `{service="app"} |= "ERROR"`
- Traces (Jaeger): choose the service `shop-app`
