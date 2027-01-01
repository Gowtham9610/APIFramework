
import requests
from core import api_client

def test_get_products():
    client = api_client.APIClient("https://dummyjson.com")
    response = client.get("/products", params={"limit": 5})
    print(response.json())
    unique_id = set()
    assert response.status_code == 200
    data = dict(response.json())

    assert "products"in data.keys() ,"products not found"
    assert isinstance(data["products"],list)
    assert len(data["products"]) == 5 ,"not 5 records"
    #print(data["products"][0].keys())
    for i in range(len(data["products"])):
        unique_id.add(data["products"][i]["id"])
        assert "id" in data["products"][i].keys()
        assert "title" in data["products"][i].keys()
        assert "price" in data["products"][i].keys()
        assert data["products"][i]["price"] > 0
        assert response.headers["Content-Type"] == "application/json; charset=utf-8"
    assert len(unique_id) == 5 ,"there are duplicates or missing id"

    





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
