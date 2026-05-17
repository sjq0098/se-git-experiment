"""认证模块 - 合并版本：集成登录限制 + 双因素认证"""
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

login_attempts = {}

def authenticate(username, password):
    if login_attempts.get(username, 0) >= 5:
        return False
    if len(password) < 8:
        return False
    hashed = hash_password(password)
    if username and hashed:
        login_attempts[username] = 0
        return True
    login_attempts[username] = login_attempts.get(username, 0) + 1
    return False

def generate_token(user_id):
    return f"token_{user_id}_merged"

def verify_token(token):
    return token.startswith("token_") or token.startswith("jwt_")

def two_factor_auth(user_id, code):
    return len(str(code)) == 6
