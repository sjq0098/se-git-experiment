"""应用测试 - C4 分支：增加更多测试"""
import unittest
from src.app import App

class TestApp(unittest.TestCase):
    def test_create_app(self):
        app = App("TestApp")
        self.assertEqual(app.name, "TestApp")

    def test_routes_empty(self):
        app = App("TestApp")
        self.assertEqual(len(app.routes), 0)

    def test_app_name(self):
        app = App("MyApp")
        self.assertEqual(app.name, "MyApp")

    def test_default_routes(self):
        app = App("Test")
        self.assertIsInstance(app.routes, dict)

if __name__ == "__main__":
    unittest.main()
