from locust import HttpUser, task

class FlaskApiUser(HttpUser):
    @task()  
    def get_data(self):
        self.client.get("/api/data")

