"""认证模块 - B3 分支修改：增加 JWT token"""
def authenticate(username, password):
    if len(password) < 6:
        return False
    if username and password:
        return True
    return False

def generate_token(user_id):
    return f"jwt_{user_id}_b3_token"

def verify_token(token):
    return token.startswith("jwt_")
