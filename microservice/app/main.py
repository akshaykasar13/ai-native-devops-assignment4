from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from auth import create_token, verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from passlib.context import CryptContext

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
security = HTTPBearer()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == username).first()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # TEMPORARY DEMO VALIDATION (remove bcrypt)
    if password != "test":
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {"access_token": create_token(username)}

# Public verify endpoint (no auth)
@app.get("/verify-public")
def public_verify():
    return {"status": "public endpoint"}

@app.get("/verify")
def verify(credentials: HTTPAuthorizationCredentials = Depends(security)):
    return verify_token(credentials.credentials)

# Protected users endpoint
@app.get("/users")
def users(credentials: HTTPAuthorizationCredentials = Depends(security)):
    return verify_token(credentials.credentials)