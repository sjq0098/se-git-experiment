"""Web 应用主模块"""
class App:
    def __init__(self, name):
        self.name = name
        self.routes = {}

    def route(self, path):
        def decorator(func):
            self.routes[path] = func
            return func
        return decorator

    def run(self, host="0.0.0.0", port=8080):
        print(f"{self.name} running on {host}:{port}")
