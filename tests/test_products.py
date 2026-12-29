
import requests

def test_get_products():
    response = requests.get("https://dummyjson.com/products?limit=5")
    data = dict(response.json())
    assert response.status_code == 200
    assert "products"in data.keys() ,"products not found"
    assert isinstance(data["products"],list)
    assert len(data["products"]) == 5 ,"not 5 records"
    #print(data["products"][0].keys())
    for i in range(len(data["products"])):
        assert "id" in data["products"][i].keys()
        assert "title" in data["products"][i].keys()
        assert "price" in data["products"][i].keys()
        assert data["products"][i]["price"] > 0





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
