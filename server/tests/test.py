def test_create_user(client, fake_users):

    response = client.post(
        "/users/insert",
        params={
            "phone": "79990000000",
            "passwd": "12345"
        }
    )

    assert response.status_code == 200
    assert response.json() == {
        "status": True
    }



def test_get_users(client, fake_users):

    client.post(
        "/users/insert",
        params={
            "phone": "79990000001",
            "passwd": "123"
        }
    )


    response = client.get(
        "/users/get_users"
    )


    assert response.status_code == 200
    assert len(response.json()) == 1



def test_get_user_id(client, fake_users):

    client.post(
        "/users/insert",
        params={
            "phone": "79990000002",
            "passwd": "123"
        }
    )


    response = client.get(
        "/users/get_id",
        params={
            "phone": "79990000002"
        }
    )


    assert response.status_code == 200
    assert response.json()["id"] == 1



def test_get_user(client, fake_users):

    client.post(
        "/users/insert",
        params={
            "phone": "79990000003",
            "passwd": "123"
        }
    )


    response = client.get(
        "/users/get_user",
        params={
            "userId": 1
        }
    )


    assert response.status_code == 200



def test_update_user(client, fake_users):

    client.post(
        "/users/insert",
        params={
            "phone": "79990000004",
            "passwd": "123"
        }
    )


    response = client.put(
        "/users/update",
        json={
            "id":1,
            "phone":"79991111111"
        }
    )


    assert response.status_code == 200
    assert response.json()["status"] is True



def test_delete_user(client, fake_users):

    client.post(
        "/users/insert",
        params={
            "phone": "79990000005",
            "passwd": "123"
        }
    )


    response = client.delete(
        "/users/delete",
        params={
            "userId":1
        }
    )


    assert response.status_code == 200
    assert response.json()["status"] is True



def test_login_user(client, fake_users):

    client.post(
        "/users/insert",
        params={
            "phone": "79990000006",
            "passwd": "123"
        }
    )


    response = client.get(
        "/users/check",
        params={
            "phone":"79990000006",
            "passwd":"123"
        }
    )


    assert response.status_code == 200
    assert response.json()["success"] is True