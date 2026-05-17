"""认证模块"""
def authenticate(username, password):
    if username and password:
        return True
    return False

def generate_token(user_id):
    return f"token_{user_id}_default"
