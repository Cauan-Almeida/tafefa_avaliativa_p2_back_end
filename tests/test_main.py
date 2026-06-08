from fastapi.testclient import TestClient

def test_create_product(client: TestClient):
    response = client.post(
        "/products/",
        json={"name": "Test Product", "description": "A test product", "price": 10.5}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Product"
    assert data["price"] == 10.5
    assert "id" in data

def test_read_products(client: TestClient):
    client.post(
        "/products/",
        json={"name": "Test Product 1", "price": 10.5}
    )
    client.post(
        "/products/",
        json={"name": "Test Product 2", "price": 20.0}
    )
    response = client.get("/products/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2

def test_read_product(client: TestClient):
    response = client.post(
        "/products/",
        json={"name": "Read Test Product", "price": 15.0}
    )
    product_id = response.json()["id"]

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Read Test Product"
    assert data["id"] == product_id

def test_read_product_not_found(client: TestClient):
    response = client.get("/products/999")
    assert response.status_code == 404

def test_update_product(client: TestClient):
    response = client.post(
        "/products/",
        json={"name": "Update Test Product", "price": 15.0}
    )
    product_id = response.json()["id"]

    response = client.put(
        f"/products/{product_id}",
        json={"name": "Updated Product Name", "description": "Updated desc", "price": 25.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Product Name"
    assert data["price"] == 25.0

def test_delete_product(client: TestClient):
    response = client.post(
        "/products/",
        json={"name": "Delete Test Product", "price": 15.0}
    )
    product_id = response.json()["id"]

    response = client.delete(f"/products/{product_id}")
    assert response.status_code == 204

    response = client.get(f"/products/{product_id}")
    assert response.status_code == 404
