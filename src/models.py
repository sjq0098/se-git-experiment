"""数据模型 - B3 分支进一步修改：增加 last_login"""
import datetime

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
        self.created_at = datetime.datetime.now()
        self.last_login = None

    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email,
            "created_at": self.created_at.isoformat(),
            "last_login": self.last_login.isoformat() if self.last_login else None
        }

    def update_login(self):
        self.last_login = datetime.datetime.now()
