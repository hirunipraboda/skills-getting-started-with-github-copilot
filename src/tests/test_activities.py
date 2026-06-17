def test_signup_activity(client):
    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": "test@example.com"}
    )

    assert response.status_code in [200, 400]