# ESOF401 Observability Stack

Containerized observability setup built with **FastAPI**, **Prometheus**, and **Grafana**.

## Services & Ports
- **FastAPI (`esof401-api`):** `http://localhost:8000` (`/`, `/health`, `/metrics`, `/docs`)
- **Prometheus:** `http://localhost:9090`
- **Grafana:** `http://localhost:3000`

## Quick Start
```bash
docker compose up -d
```