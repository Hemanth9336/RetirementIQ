# Portable local Docker release

Use Docker Desktop with Linux containers and Docker Compose v2. From the repository root in PowerShell:

```powershell
docker compose up --build --wait
```

Open http://127.0.0.1:8080 locally. The unprivileged NGINX container serves the Vite production build and forwards /api/ to the API container. The browser therefore uses one origin. FastAPI liveness and readiness are available at http://127.0.0.1:8000/health/live and http://127.0.0.1:8000/health/ready. Both host bindings are loopback-only.

Load the fictional example, run the projection, and compare retirement age 60 to 61. FIN-001 projects INR 58,949,977.83 at age 60. The variant projects INR 65,033,083.66 at age 61.

```powershell
docker compose ps
docker compose logs --tail 50
docker compose down
```

If a host port is busy, set $env:WEB_HOST_PORT or $env:API_HOST_PORT before starting Compose. Open the selected web host port. The proxy still uses the internal API port. If image pulls or package installation are unavailable, use the [native setup](../README.md#run-locally-on-windows). No database, volumes, provider tokens or billing are needed. This is a local fallback. The hosted frontend remains the Render Static Site defined by render.yaml.

## Distribution and license

The portable package distributes project source under the MIT license. It pulls the documented upstream images at build time and does not bundle Docker Desktop. Docker Desktop is free for personal use, education and non-commercial open source under Docker's published categories. Review the terms for organizational or government use. The native setup remains available. [Docker Desktop license terms](https://docs.docker.com/subscription-billing/desktop-license/)
