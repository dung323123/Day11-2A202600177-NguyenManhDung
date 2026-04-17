# My Production Agent - Day 12 Submission

## Student
- Name: Nguyen Manh Dung
- Student ID: 2A202600177
- Date: 2026-04-17

## Project Summary

Production-style FastAPI agent with:
- API key authentication
- Redis-backed rate limiting and budget guard
- Health and readiness endpoints
- Stateless storage in Redis
- Multi-stage Docker build
- Railway deployment

## Structure

```text
my-production-agent/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── auth.py
│   ├── rate_limiter.py
│   ├── cost_guard.py
│   └── utils/mock_llm.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .dockerignore
├── railway.toml
├── DEPLOYMENT.md
├── MISSION_ANSWERS.md
├── images/
└── screenshots/
```

## Local Run

```bash
docker compose up --build --scale agent=3
```

## Railway Run

```bash
railway up
```

## Public URL

`https://my-lab11-production.up.railway.app`

## API Test Commands

```bash
curl https://my-lab11-production.up.railway.app/health
curl https://my-lab11-production.up.railway.app/ready

curl -X POST https://my-lab11-production.up.railway.app/ask \
  -H "X-API-Key: my-production-key" \
  -H "Content-Type: application/json" \
  -d '{"question":"Hello"}'
```

## Evidence Screenshots

### Railway dashboard (running service)
![Railway Dashboard](screenshots/dashboard.png)

### Public URL reachable
![Public URL Running](screenshots/running.png)

### Service URL reachable (terminal/browser capture)
![Service URL](images/screenshot-running-url.png)

### Health check (200)
![Health 200](images/command_check_health.png)

### Ready check (200)
![Ready 200](images/command-check-ready.png)

### Auth required (401 without key)
![Ask 401](images/command-check-401.png)

### Ask success (200 with key)
![Ask 200](images/command-check-200.png)

### Rate limit (429)
![Rate limit 429](images/command-check-429.png)

## Notes For Grading

- Deployment config included: `railway.toml`
- Full report included: `MISSION_ANSWERS.md`, `DEPLOYMENT.md`
- Checklist screenshots included in `screenshots/`:
  - `screenshots/dashboard.png`
  - `screenshots/running.png`
