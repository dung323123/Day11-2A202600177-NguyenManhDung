# Deployment Information

## Public URL
https://my-lab11-production.up.railway.app

## Platform
Railway

## Service
- Project: `my-lab11`
- App service: `my-lab11`
- Redis service: `Redis`

## Test Commands

### Health Check
```bash
curl https://my-lab11-production.up.railway.app/health
```

### Readiness Check
```bash
curl https://my-lab11-production.up.railway.app/ready
```

### API Test (with authentication)
```bash
curl -X POST https://my-lab11-production.up.railway.app/ask \
  -H "X-API-Key: my-production-key" \
  -H "Content-Type: application/json" \
  -d '{"question": "Hello"}'
```

### API Test (without key / wrong key)
```bash
curl -X POST https://my-lab11-production.up.railway.app/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Hello"}'
# Expected: 401
```

## Environment Variables Set (App Service)
- `PORT=8000`
- `AGENT_API_KEY=my-production-key`
- `REDIS_URL=redis://default:<redacted>@redis.railway.internal:6379`
- `LOG_LEVEL=INFO`
- `RATE_LIMIT_PER_MINUTE=60`
- `MONTHLY_BUDGET_USD=10`

## Deployment Notes
1. Service is deployed via Dockerfile using `railway up`.
2. Docker CMD binds to `0.0.0.0` and reads `PORT` dynamically.
3. Redis must be created as a separate Railway service and app must receive Redis internal URL through `REDIS_URL`.

## Screenshots
-  Deployment dashboard screenshot: `screenshots/dashboard.png`
-  Service healthy/running screenshot: `screenshots/running.png`
-  Curl test result screenshot: `screenshots/test.png`

## Final Verification Checklist
- [ ] `/health` returns 200 from public URL
- [ ] `/ready` returns 200 from public URL
- [ ] `/ask` without API key returns 401
- [ ] `/ask` with API key returns 200
- [ ] Rate limit returns 429 after threshold
