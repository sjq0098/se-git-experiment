"""认证模块 - C4 分支：增加登录次数限制"""
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

login_attempts = {}

def authenticate(username, password):
    if login_attempts.get(username, 0) >= 5:
        return False
    hashed = hash_password(password)
    if username and hashed:
        login_attempts[username] = 0
        return True
    login_attempts[username] = login_attempts.get(username, 0) + 1
    return False

def generate_token(user_id):
    return f"token_{user_id}_c4_enhanced"
