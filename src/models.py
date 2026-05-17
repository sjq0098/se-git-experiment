"""数据模型 - C4 分支：增加 role + status"""
class User:
    def __init__(self, username, email, role="user"):
        self.username = username
        self.email = email
        self.role = role
        self.status = "active"

    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "status": self.status,
        }

    def deactivate(self):
        self.status = "inactive"
