"""应用测试"""
import unittest
from src.app import App

class TestApp(unittest.TestCase):
    def test_create_app(self):
        app = App("TestApp")
        self.assertEqual(app.name, "TestApp")

    def test_routes(self):
        app = App("TestApp")
        self.assertEqual(len(app.routes), 0)

if __name__ == "__main__":
    unittest.main()
