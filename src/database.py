"""数据库连接模块"""
class Database:
    def __init__(self, db_url):
        self.db_url = db_url
        self.connected = False

    def connect(self):
        self.connected = True
        print(f"Connected to {self.db_url}")

    def disconnect(self):
        self.connected = False
