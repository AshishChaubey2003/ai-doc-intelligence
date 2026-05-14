"""
Load Testing with Locust
Run: locust -f tests/load_test.py --headless -u 50 -r 10 --run-time 60s --host http://localhost:8000
"""
from locust import HttpUser, task, between
import json

AUTH_TOKEN = ""   # Set after first login


class DocIntelligenceUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        """Login before running tasks."""
        # Register
        self.client.post("/api/auth/register", json={
            "email": f"loadtest_{id(self)}@example.com",
            "password": "loadtest123",
            "full_name": "Load Test User",
        })
        # Login
        resp = self.client.post("/api/auth/login", json={
            "email": f"loadtest_{id(self)}@example.com",
            "password": "loadtest123",
        })
        if resp.status_code == 200:
            self.token = resp.json()["access_token"]
            self.headers = {"Authorization": f"Bearer {self.token}"}
        else:
            self.token = None
            self.headers = {}

    @task(5)
    def health_check(self):
        self.client.get("/health")

    @task(3)
    def list_documents(self):
        if self.headers:
            self.client.get("/api/documents/", headers=self.headers)

    @task(2)
    def query_documents(self):
        if self.headers:
            self.client.post(
                "/api/query/",
                json={"query": "What is the main topic of the document?"},
                headers=self.headers,
            )

    @task(1)
    def query_history(self):
        if self.headers:
            self.client.get("/api/query/history", headers=self.headers)