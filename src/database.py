"""数据库连接模块 - B3 分支修改：增加连接池"""
class Database:
    def __init__(self, db_url, pool_size=5):
        self.db_url = db_url
        self.pool_size = pool_size
        self.connected = False

    def connect(self):
        self.connected = True
        print(f"Connected to {self.db_url} (pool={self.pool_size})")

    def disconnect(self):
        self.connected = False

    def get_pool_status(self):
        return {"size": self.pool_size, "active": self.connected}
