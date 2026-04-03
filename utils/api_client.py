import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_posts():
    return requests.get(f"{BASE_URL}/posts")

def create_post(data):
    return requests.post(f"{BASE_URL}/posts", json=data)