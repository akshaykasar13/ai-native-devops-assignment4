import jwt
from fastapi import HTTPException

SECRET_KEY = "supersecret"   # must match Kubernetes secret
ALGORITHM = "HS256"

def create_token(username: str):
    payload = {
        "sub": username,
        "iss": "testkey",   # must match Kubernetes key
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")