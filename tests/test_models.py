"""模型测试"""
import unittest
from src.models import User

class TestUser(unittest.TestCase):
    def test_create_user(self):
        user = User("alice", "alice@example.com")
        self.assertEqual(user.username, "alice")

    def test_to_dict(self):
        user = User("bob", "bob@example.com")
        d = user.to_dict()
        self.assertEqual(d["username"], "bob")

if __name__ == "__main__":
    unittest.main()
