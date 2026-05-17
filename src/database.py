"""数据库连接模块 - 合并版本：重试 + 查询 + 连接池"""
class Database:
    def __init__(self, db_url, pool_size=5, max_retries=3):
        self.db_url = db_url
        self.pool_size = pool_size
        self.max_retries = max_retries
        self.connected = False

    def connect(self):
        for attempt in range(self.max_retries):
            try:
                self.connected = True
                print(f"Connected to {self.db_url} (pool={self.pool_size}, attempt {attempt+1})")
                return
            except Exception:
                continue
        raise ConnectionError("Failed to connect")

    def disconnect(self):
        self.connected = False

    def query(self, sql):
        if not self.connected:
            raise RuntimeError("Not connected")
        return f"Result of: {sql}"
