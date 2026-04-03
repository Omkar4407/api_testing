from utils.api_client import create_post
from utils.logger import logger

def test_get_posts(posts_response):
    logger.info("Testing GET posts API")
    assert posts_response.status_code == 200
    assert len(posts_response.json()) > 0

def test_create_post():
    data = {
        "title": "Omkar",
        "body": "Testing",
        "userId": 1
    }

    response = create_post(data)
    assert response.status_code == 201

def test_invalid_endpoint():
    import requests
    response = requests.get("https://jsonplaceholder.typicode.com/invalid")
    
    assert response.status_code == 404

def test_response_structure(posts_response):
    data = posts_response.json()
    
    assert isinstance(data, list)
    assert "title" in data[0]