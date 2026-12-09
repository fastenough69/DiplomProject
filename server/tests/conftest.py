import sys
import os
import pytest
from fastapi.testclient import TestClient

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../server")
    )
)

from main import app


@pytest.fixture
def client():
    """
    Тестовый клиент FastAPI
    """
    with TestClient(app) as client:
        yield client


class FakeUserTable:
    """
    Имитация users таблицы
    """

    def __init__(self):
        self.users = {}
        self.counter = 1


    async def insert_into_table(self, phone, password):
        self.users[self.counter] = {
            "id": self.counter,
            "phone": phone,
            "password": password
        }

        self.counter += 1


    async def get_id_user(self, phone):
        for user in self.users.values():
            if user["phone"] == phone:
                return user["id"]

        return False


    async def get_user(self, user_id):
        return self.users.get(user_id)


    async def get_data(self):
        return list(self.users.values())


    async def up_user(self, user_id, phone):
        if user_id in self.users:
            self.users[user_id]["phone"] = phone


    async def deleted_row(self, user_id):
        self.users.pop(user_id, None)


    async def check_user(self, phone, passwd):
        for user in self.users.values():
            if user["phone"] == phone:
                return True

        return False



@pytest.fixture
def fake_users(monkeypatch):

    from main import user_table

    fake = FakeUserTable()

    monkeypatch.setattr(
        "main.user_table",
        fake
    )

    return fake