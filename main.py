from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
import time
from backoff import BackoffPreventor

app = FastAPI()
preventor = BackoffPreventor()


class AuthIn(BaseModel):
    username: str
    password: str
    deviceid: str


@app.post("/auth")
async def auth(payload: AuthIn, request: Request):
    """Auth endpoint that applies exponential backoff on failures.

    Usage: POST /auth with JSON {"username","password","deviceid"}.
    Successful credential pair in this demo: username=="admin", password=="secret".
    """
    key = f"{payload.username}:{payload.deviceid}"
    allowed, retry_after = preventor.is_allowed(key)
    if not allowed:
        raise HTTPException(status_code=429, detail="Too many attempts", headers={"Retry-After": str(int(retry_after))})

    # ---- Demo auth logic (replace with real check) ----
    if payload.username == "admin" and payload.password == "secret":
        preventor.reset(key)
        return {"status": "ok"}

    # Failed attempt -> record and return Retry-After header
    wait = preventor.record_failure(key)
    raise HTTPException(status_code=401, detail="Invalid credentials", headers={"Retry-After": str(int(wait))})
