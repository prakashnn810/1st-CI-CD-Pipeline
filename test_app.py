from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello Prakash! My first CI/CD pipeline is working!" in response.data
