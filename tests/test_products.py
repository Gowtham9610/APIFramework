import pytest
import requests

def test_get_products():
    respo = requests.get("https://dummyjson.com/products?limit=1&utm_source=chatgpt.com")
    data = respo.json()
    assert data is not None


def test_get_products_by_id():
    respo = requests.get("https://dummyjson.com/products/1?utm_source=chatgpt.com")
    data = respo.json()
    assert data is not None

def test_get_users():
    respo = requests.get("https://dummyjson.com/users?utm_source=chatgpt.com")
    data = respo.json()
    assert data is not None

def test_get_users_cart():
    respo = requests.get("https://dummyjson.com/users/6/carts?utm_source=chatgpt.com")
    data = respo.json()
    assert data is not None
