# Contributing

Thanks for helping improve the lab!

## Run the app only (no Elastic stack)

```bash
pip install -r app/requirements.txt
cd app && uvicorn main:app --reload   # http://localhost:8000/docs
```

## Run the full lab

```bash
cp .env.example .env
docker compose up -d   # app + OTel Collector + Elasticsearch + Kibana
```

## Tests

```bash
pip install -r app/requirements.txt pytest httpx
pytest tests -q
```

Tests use FastAPI's TestClient and need no running Elastic/OTel backend.
Please add a test for any endpoint or behaviour change, and keep
`SIMULATE_LATENCY` behaviour intact — the latency scenario is the point
of the lab.
