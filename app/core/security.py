from pwdlib import PasswordHash
from dotenv import load_dotenv
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta, UTC
import os
import secrets
import hashlib
import jwt


load_dotenv()

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password:str, hashed_pwd: str) -> bool:
    return password_hash.verify(password, hashed_pwd)

def generate_session_token() -> str:
    session_token = secrets.token_urlsafe(32)

    return session_token
    
def hash_session_token(session_token: str) -> str:
    token_hash = hashlib.sha256(session_token.encode("utf-8")).hexdigest()

    return token_hash

def verify_token(token: str, hash_token: str) -> bool:
    candidate = hashlib.sha256(token.encode("utf-8")).hexdigest()

    return secrets.compare_digest(candidate, hash_token)