"""应用测试 - B3 分支修改：增加路由测试"""
import unittest
from src.app import App

class TestApp(unittest.TestCase):
    def test_create_app(self):
        app = App("TestApp")
        self.assertEqual(app.name, "TestApp")

    def test_routes_empty(self):
        app = App("TestApp")
        self.assertEqual(len(app.routes), 0)

    def test_add_route(self):
        app = App("TestApp")
        @app.route("/hello")
        def hello():
            return "Hello World"
        self.assertIn("/hello", app.routes)

if __name__ == "__main__":
    unittest.main()
