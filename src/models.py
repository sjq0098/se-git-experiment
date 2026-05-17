"""数据模型 - 合并版本：role + status + created_at + last_login"""
import datetime

class User:
    def __init__(self, username, email, role="user"):
        self.username = username
        self.email = email
        self.role = role
        self.status = "active"
        self.created_at = datetime.datetime.now()
        self.last_login = None

    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "last_login": self.last_login.isoformat() if self.last_login else None,
        }

    def deactivate(self):
        self.status = "inactive"

    def update_login(self):
        self.last_login = datetime.datetime.now()
