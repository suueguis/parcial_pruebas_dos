from locust import HttpUser, task, between


class RechargeUser(HttpUser):
    """Simulates concurrent users hitting the recharge calculation API."""

    wait_time = between(0.1, 0.5)

    @task(3)
    def calculate_standard_medium_recharge(self):
        self.client.post(
            "/calculate-recharge",
            json={"amount": 15000, "is_premium": False},
        )

    @task(2)
    def calculate_premium_high_recharge(self):
        self.client.post(
            "/calculate-recharge",
            json={"amount": 35000, "is_premium": True},
        )

    @task(2)
    def calculate_standard_high_recharge(self):
        self.client.post(
            "/calculate-recharge",
            json={"amount": 50000, "is_premium": False},
        )

    @task(1)
    def calculate_minimum_recharge(self):
        self.client.post(
            "/calculate-recharge",
            json={"amount": 1000, "is_premium": False},
        )

    @task(1)
    def health_check(self):
        self.client.get("/health")
