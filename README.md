# hello-service

Minimal stateless FastAPI demonstration microservice built for live KubeDeploy major project viva demonstrations.

## Endpoints

| Method & Path | Description | Auth Required |
|---|---|---|
| `GET /` | Returns a JSON welcome message | None |
| `GET /health` | Kubernetes liveness/readiness check (`HTTP 200`) | None |
| `GET /metrics` | Prometheus HTTP request and latency metrics (`http_requests_total`, `http_request_duration_seconds`) | None |

## Contract Highlights

- **Runtime Port:** `8000`
- **Database Required:** None (`database_mode: none`)
- **Environment Variables Required:** None
- **Non-Root Container:** Multi-stage `python:3.12-slim` image running as non-root `appuser`
- **CI Checks:** GitHub Actions `.github/workflows/ci.yml` exposes `test` and `docker-build` jobs matching KubeDeploy's mandatory CI gate

## Local Verification

```bash
pip install -r requirements.txt
pytest -v -p no:anyio
docker build --platform linux/amd64 --provenance=false -t hello-service:local .
docker run --rm -p 18000:8000 hello-service:local
```
