"""认证模块 - B2 分支修改：增加密码哈希"""
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def authenticate(username, password):
    hashed = hash_password(password)
    if username and hashed:
        return True
    return False

def generate_token(user_id):
    return f"token_{user_id}_b2_secure"
