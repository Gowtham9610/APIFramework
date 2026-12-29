
import requests

def test_get_products():
    response = requests.get("https://dummyjson.com/products?limit=1")
    data = response.json()
    assert data is not None


def test_get_products_by_id():
    response = requests.get("https://dummyjson.com/products/1")
    data = response.json()
    assert data is not None

def test_get_users():
    response = requests.get("https://dummyjson.com/users")
    data = response.json()
    assert data is not None

def test_get_users_cart():
    response = requests.get("https://dummyjson.com/users/6/carts")
    data = response.json()
    assert data is not None
