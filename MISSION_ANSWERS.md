# Day 12 Lab - Mission Answers

## Student Information
- Student Name: Nguyễn Mạnh Dũng
- Student ID: 2A202600177
- Date: 2026-04-17

## Part 1: Localhost vs Production

### Exercise 1.1: Anti-patterns found in `01-localhost-vs-production/develop/app.py`
1. Hardcoded secrets (`OPENAI_API_KEY`, `DATABASE_URL`) in source code.
2. Debug-style config hardcoded (`DEBUG = True`, static constants in code).
3. `print()` logging and secret leakage in logs (`Using key: ...`).
4. Missing health check endpoint (no `/health`).
5. Fixed host/port (`localhost:8000`) and not reading from env.
6. `reload=True` in startup path (unsafe for production).

### Exercise 1.3: Comparison table
| Feature | Develop | Production | Why Important? |
|---------|---------|------------|----------------|
| Config | Hardcoded (`OPENAI_API_KEY`, `DATABASE_URL`, fixed port) | Env-based settings (`PORT`, `DEBUG`, `ENVIRONMENT`, etc.) | Avoid secret leaks and support environment-specific deploys without code changes |
| Health check | None | `/health`, `/ready`, `/metrics` | Required by cloud load balancers/orchestrators for liveness/readiness |
| Logging | `print()` and secret exposure | Structured logging (JSON style) | Better observability and safer log content |
| Shutdown | Abrupt | Lifecycle + SIGTERM handling | Prevents dropped requests on restart/scale down |
| Networking | `localhost` binding only | `0.0.0.0` binding | Needed for container/cloud ingress traffic |
| Input validation | Minimal | Validates body, returns 422 when invalid | Improves API reliability and error handling |
| CORS/security | Not configured | CORS middleware via settings | Controls allowed origins in production APIs |

## Part 2: Docker

### Exercise 2.1: Dockerfile questions (`02-docker/develop/Dockerfile`)
1. Base image: `python:3.11`
2. Working directory: `/app`
3. Why copy `requirements.txt` first: to leverage Docker layer cache and speed up rebuilds when app code changes.
4. CMD vs ENTRYPOINT:
   - `CMD` sets default command and is easy to override at runtime.
   - `ENTRYPOINT` defines the main executable and runtime args are appended.

### Exercise 2.3: Image size comparison
- Develop image (`my-agent:develop`): `1.15GB`
- Production-style multi-stage image (`my-production-agent-agent:latest`): `154MB`
- Difference: ~`86.9%` smaller

### Exercise 2.3: Multi-stage analysis
- Stage 1 (builder): installs dependencies/build artifacts.
- Stage 2 (runtime): copies only runtime dependencies + app code.
- Why smaller: no build toolchain/cache in final image, smaller runtime footprint, less attack surface.

### Exercise 2.4: Compose stack architecture (implemented in `my-production-agent/docker-compose.yml`)
- `agent` (FastAPI service)
- `redis` (state, rate-limit and budget keys)
- `nginx` (reverse proxy/load balancing entrypoint)
- Traffic: `client -> nginx -> agent`, while `agent <-> redis`.

## Part 3: Cloud Deployment

### Exercise 3.1: Railway deployment
- Platform: Railway
- Public URL: `https://my-lab11-production.up.railway.app`
- Service deployed using Dockerfile (`railway up`).

### Current deployment status
- Deployment completed successfully at least once (build + container startup logs observed).
- Need final verification after setting `REDIS_URL` in app service and re-deploy (see missing items section).

## Part 4: API Security

### Exercise 4.1-4.3: Test results summary
- `GET /health` -> `200`, returns status payload.
- `GET /ready` -> `200`, readiness true (when Redis reachable).
- `POST /ask` with invalid API key -> `401` / `Invalid API key`.
- `POST /ask` with valid key -> expected `200` (to be re-checked on public Railway URL).

### Exercise 4.4: Cost guard implementation
- `check_budget()` checks monthly spent amount in Redis key `budget:{user_id}:{YYYY-MM}`.
- Returns `402` when spending exceeds `MONTHLY_BUDGET_USD`.
- `record_spending()` increments monthly spend in Redis and applies TTL.

## Part 5: Scaling & Reliability

### Exercise 5.1-5.5: Implementation notes
- Stateless conversation state stored in Redis (history list per user key).
- Sliding-window rate limiting implemented via Redis sorted set.
- Docker Compose test with scaling was executed: `docker compose up --scale agent=3`.
- Runtime verification showed `agent-1`, `agent-2`, `agent-3` healthy locally.
- Healthcheck configured for service-level supervision.

## Part 6: Final Project Notes
- Final implementation directory used: `my-production-agent/`
- Production concerns addressed: env-config, auth, rate limit, budget guard, health/readiness, Redis-backed state, multi-stage Docker build.

## Missing Information To Finalize Submission
1. Student identity fields (name, student ID).
2. Public URL end-to-end validation outputs after latest Railway config.
3. Screenshot links for deployment dashboard, running service, and test commands.
4. GitHub repository URL for submission.
