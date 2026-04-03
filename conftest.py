import pytest
from utils.api_client import get_posts

@pytest.fixture
def posts_response():
    return get_posts()