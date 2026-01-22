import requests
from config import BASE_URL, REQUEST_TIMEOUT
from session import Session

class ApiClient:
    
    @staticmethod
    def _send(method, endpoint, data=None, params=None):
        url = f"{BASE_URL}{endpoint}"
        headers = {
            "Content-Type": "application/json"
        }
        
        if Session.token:
            headers["Authorization"] = f"Bearer {Session.token}"
        
        response = requests.request(
            method=method,
            url=url,
            json=data,
            params=params,
            headers=headers,
            timeout=REQUEST_TIMEOUT
        )
        
        if response.status_code == 401:
            Session.clear()
            
        response.raise_for_status() 
        
        if not response.content:
            return {}
            
        return response.json()

    @staticmethod
    def post(endpoint, data=None):
        return ApiClient._send("POST", endpoint, data=data)

    @staticmethod
    def get(endpoint, params=None):
        return ApiClient._send("GET", endpoint, params=params)

    @staticmethod
    def put(endpoint, data=None):
        return ApiClient._send("PUT", endpoint, data=data)

    @staticmethod
    def delete(endpoint):
        return ApiClient._send("DELETE", endpoint)