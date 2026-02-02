# Exponential Backoff Brute-Force Preventor (Demo)

Files added:

- [main.py](main.py) – FastAPI app exposing `/auth`.
- [backoff.py](backoff.py) – in-memory exponential backoff logic.
- [requirements.txt](requirements.txt) – dependencies.

Run locally:

```bash
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

Example requests:

```bash
# failed attempt
curl -X POST http://127.0.0.1:8000/auth -H 'Content-Type: application/json' -d '{"username":"admin","password":"wrong","deviceid":"dev1"}'

# successful attempt
curl -X POST http://127.0.0.1:8000/auth -H 'Content-Type: application/json' -d '{"username":"admin","password":"secret","deviceid":"dev1"}'
```

Notes:
- Keying is `username:deviceid`. For production, consider IP/device risk, persistent storage, logging, and rate-limit headers.
