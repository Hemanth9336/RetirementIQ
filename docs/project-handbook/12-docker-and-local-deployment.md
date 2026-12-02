# Docker and local deployment

A Docker image packages dependencies and startup commands. A container runs the built image. [Compose](../../compose.yaml) connects the local frontend and API and exposes their ports. The [root Dockerfile](../../Dockerfile) installs pinned Python dependencies and launches Uvicorn with the configured PORT. The [frontend Dockerfile](../../frontend/Dockerfile) builds frontend assets and serves them in Nginx. HTTPS in the hosted deployment terminates at Render. Local loopback HTTP is for development.

In the repository root, where both ports are available:

```powershell
docker compose config --quiet
docker compose up --build --wait --wait-timeout 120
docker compose ps
Invoke-RestMethod http://127.0.0.1:8000/health/ready
(Invoke-WebRequest http://127.0.0.1:8080).StatusCode
python scripts/compose_smoke.py
```

If a port is busy, use `Get-NetTCPConnection -LocalPort 8000 -State Listen` to identify the PID. Check the process and project ownership before taking any action. If the stack already runs, verify it without restarting it. Read `docker compose logs --tail 60` when a build or health check fails. Local testing can alternatively use native FastAPI and Vite as described in the [README](../../README.md).

WSL2 can run the Docker Desktop Linux engine on Windows. Record the actual backend used separately if diagnosing Docker. PostgreSQL running elsewhere on the machine does not belong to the application's Compose stack. Portable Docker uses the [published RC1 asset](https://github.com/Hemanth9336/RetirementIQ/releases/tag/v1.0.0-rc.1) and its checksum. It can support demonstrations when the hosted preview is unavailable.
