import os
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

import pytest
from app import app, db, Student


@pytest.fixture
def client():
    with app.app_context():
        db.drop_all()
        db.create_all()
        yield app.test_client()


def add_ali(client):
    client.post("/add", data={"name": "Ali", "course": "DevOps"})


def test_add_student(client):
    add_ali(client)
    assert Student.query.count() == 1


def test_view_students(client):
    add_ali(client)
    response = client.get("/")
    assert response.status_code == 200
    assert b"Ali" in response.data


def test_update_student(client):
    add_ali(client)
    client.post("/update/1", data={"name": "Ali", "course": "Cloud"})
    assert db.session.get(Student, 1).course == "Cloud"


def test_delete_student(client):
    add_ali(client)
    client.post("/delete/1")
    assert Student.query.count() == 0
