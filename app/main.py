from fastapi import FastAPI
from app.metrics import register_metrics

APP_NAME = "hello-service"
APP_VERSION = "0.1.0"

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Minimal stateless FastAPI demonstration microservice for KubeDeploy",
)

register_metrics(app)


@app.get("/", tags=["Greeting"])
def read_root() -> dict[str, str]:
    """Returns a simple JSON welcome payload."""
    return {
        "message": "Welcome to hello-service deployed via KubeDeploy!",
        "service": APP_NAME,
        "version": APP_VERSION,
    }


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    """Kubernetes liveness and readiness probe endpoint."""
    return {
        "status": "healthy",
        "service": APP_NAME,
        "version": APP_VERSION,
    }
