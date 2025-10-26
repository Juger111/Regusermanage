import pytest
import sqlite3
import os
from registration import registration


@pytest.fixture(scope="module", autouse=True)
def setup_db():
    registration.create_db()
    yield
    if os.path.exists('users.db'):
        os.remove('users.db')


def test_create_db():
    registration.create_db()
    with sqlite3.connect('users.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        assert cursor.fetchone() is not None


def test_add_user_success():
    result = registration.add_user('user1', 'user1@mail.com', 'pass')
    assert result is True


def test_add_user_duplicate():
    registration.add_user('user1', 'user1@mail.com', 'pass')
    result = registration.add_user('user1', 'user1@mail.com', 'pass')
    assert result is False


def test_add_user_invalid_input():
    assert registration.add_user('', '', '') is False


def test_authenticate_user_success():
    registration.add_user('user2', 'user2@mail.com', '123')
    assert registration.authenticate_user('user2', '123') is True


def test_authenticate_user_wrong_password():
    assert registration.authenticate_user('user2', 'wrong') is False


def test_authenticate_user_nonexistent():
    assert registration.authenticate_user('no_user', '123') is False


def test_authenticate_user_empty_input():
    assert registration.authenticate_user('', '') is False


def test_display_users_returns_list():
    registration.add_user('user3', 'user3@mail.com', 'xyz')
    users = registration.display_users()
    assert isinstance(users, list)
    assert all(len(u) == 2 for u in users)
