import requests
from requests.auth import HTTPBasicAuth

class NSOClient:
    def __init__(self, base_url, username, password, timeout=15):
        self.base_url = base_url.rstrip("/")
        self.auth = HTTPBasicAuth(username, password)
        self.headers = {
            "Content-Type": "application/yang-data+json",
            "Accept": "application/yang-data+json"
        }
        self.timeout = timeout

    def post(self, path, payload):
        url = f"{self.base_url}{path}"
        response = requests.post(
            url,
            auth=self.auth,
            headers=self.headers,
            json=payload,
            timeout=self.timeout
        )
        if not response.ok:
            print(f"Error response: {response.status_code}")
            print(f"Error body: {response.text}")
        response.raise_for_status()
        return response.json() if response.content else {}

    def post_operation(self, path, payload=None):
        url = f"{self.base_url}{path}"
        response = requests.post(
            url,
            auth=self.auth,
            headers=self.headers,
            json=payload or {},
            timeout=self.timeout
        )
        response.raise_for_status()
        return response.json() if response.content else {}

    def put(self, path, payload):
        url = f"{self.base_url}{path}"
        response = requests.put(
            url,
            auth=self.auth,
            headers=self.headers,
            json=payload,
            timeout=self.timeout
        )
        if not response.ok:
            print(f"Error response: {response.status_code}")
            print(f"Error body: {response.text}")
        response.raise_for_status()
        return response.json() if response.content else {}

