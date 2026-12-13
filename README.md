# ESOF401 Observability & DevOps Stack

Containerized microservices observability and CI/CD pipeline built with **FastAPI**, **Prometheus**, **Grafana**, **Loki**, **Promtail**, and **GitHub Actions (GHCR)**.

## Architecture & Services

| Service | Container Name | Port | Description |
| :--- | :--- | :--- | :--- |
| **FastAPI App** | `esof401-api` | `8000` | Python REST API exposing `/`, `/health`, `/warning`, `/error`, and `/metrics` with JSON structured logging |
| **Prometheus** | `prometheus` | `9090` | Scrapes metrics from `esof401-api` and evaluates alerting rules (`alerts.yml`) |
| **Grafana** | `grafana` | `3000` | Visualizes real-time metrics dashboards and queries centralized logs from Loki |
| **Loki** | `loki` | `3100` | Log aggregation engine storing structured container logs |
| **Promtail** | `promtail` | — | Collects Docker container logs via `/var/run/docker.sock` and ships them to Loki |

## Alerting Rules (`alerts.yml`)
- **ApiServiceDown:** Triggers if `up{job="esof401-api"} == 0` for 30s (`critical`).
- **HighHttpErrorRate:** Triggers if HTTP 5xx error ratio exceeds 20% over 2m (`warning`).
- **HighResponseLatency:** Triggers if 95th percentile latency exceeds 0.5s for 30s (`warning`).

## CI/CD Pipeline (`.github/workflows/ci.yml`)
1. **Automated Testing:** Runs `pytest` unit tests on every push and pull request to `main`.
2. **Container Build & Push:** Authenticates to GitHub Container Registry (`ghcr.io`) and pushes tagged images (`latest` and commit SHA).
3. **Deployment Verification:** Pulls the newly published image from `ghcr.io/omerbahce46/esof401-api:latest` to verify registry availability.

## Quick Start

```bash
docker compose up -d