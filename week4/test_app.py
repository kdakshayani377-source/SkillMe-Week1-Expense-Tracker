from app import app

def test_dashboard():
    app.config["TESTING"] = True

    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200

def test_add_expense():
    app.config["TESTING"] = True

    with app.test_client() as client:
        response = client.post("/", data={
            "date": "2025-03-23",
            "category": "Testing",
            "description": "Pytest Expense",
            "amount": "150"
        }, follow_redirects=True)

        assert response.status_code == 200
        assert b"Pytest Expense" in response.data
