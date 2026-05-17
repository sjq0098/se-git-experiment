"""数据模型 - B2 分支修改：增加 role 字段"""
class User:
    def __init__(self, username, email, role="user"):
        self.username = username
        self.email = email
        self.role = role

    def to_dict(self):
        return {"username": self.username, "email": self.email, "role": self.role}

    def is_admin(self):
        return self.role == "admin"
