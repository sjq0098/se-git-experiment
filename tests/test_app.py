"""应用测试 - 合并版本：综合所有测试"""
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

    def test_route_decorator(self):
        app = App("TestApp")
        @app.route("/api")
        def api():
            return "API"
        self.assertEqual(len(app.routes), 1)

    def test_multiple_routes(self):
        app = App("TestApp")
        @app.route("/a")
        def a(): return "A"
        @app.route("/b")
        def b(): return "B"
        self.assertEqual(len(app.routes), 2)

if __name__ == "__main__":
    unittest.main()
