"""认证模块 - B3 分支进一步修改：增加双因素认证"""
def authenticate(username, password):
    if len(password) < 8:
        return False
    if username and password:
        return True
    return False

def generate_token(user_id):
    return f"jwt_{user_id}_b3_2fa"

def verify_token(token):
    return token.startswith("jwt_")

def two_factor_auth(user_id, code):
    """双因素认证"""
    return len(str(code)) == 6
