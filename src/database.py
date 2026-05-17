"""数据库连接模块 - C4 分支：增加重试机制"""
class Database:
    def __init__(self, db_url, max_retries=3):
        self.db_url = db_url
        self.max_retries = max_retries
        self.connected = False

    def connect(self):
        for attempt in range(self.max_retries):
            try:
                self.connected = True
                print(f"Connected to {self.db_url} (attempt {attempt+1})")
                return
            except Exception:
                continue
        raise ConnectionError("Failed to connect")

    def disconnect(self):
        self.connected = False
