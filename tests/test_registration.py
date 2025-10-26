import pytest
import sqlite3
import os
from registration import registration


# --- Создаём БД один раз для всех тестов и удаляем в конце ---
@pytest.fixture(scope="session", autouse=True)
def setup_db():
    registration.create_db()
    yield
    try:
        if os.path.exists('users.db'):
            os.remove('users.db')
    except PermissionError:
        # если файл занят — пропускаем удаление
        pass


# --- Очищаем таблицу перед каждым тестом ---
@pytest.fixture(autouse=True)
def clean_users_table():
    with sqlite3.connect('users.db') as conn:
        conn.execute("DELETE FROM users")
        conn.commit()


# --- Тесты ---

def test_create_db():
    """Проверяет, что таблица users создана."""
    registration.create_db()
    with sqlite3.connect('users.db') as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        assert cursor.fetchone() is not None


def test_add_user_success():
    """Проверяет, что новый пользователь успешно добавляется."""
    result = registration.add_user('testuser1', 'test1@mail.com', 'pass')
    assert result is True


def test_add_user_duplicate():
    """Проверяет, что повторный логин не добавляется."""
    registration.add_user('testuser', 'test@mail.com', 'pass')
    result = registration.add_user('testuser', 'test@mail.com', 'pass')
    assert result is False


def test_add_user_invalid_input():
    """Проверяет добавление пользователя с пустыми данными."""
    assert registration.add_user('', '', '') is False


def test_authenticate_user_success():
    """Проверяет успешную аутентификацию."""
    registration.add_user('user2', 'user2@mail.com', '123')
    assert registration.authenticate_user('user2', '123') is True


def test_authenticate_user_wrong_password():
    """Проверяет, что при неверном пароле вход не выполняется."""
    registration.add_user('user3', 'user3@mail.com', 'abc')
    assert registration.authenticate_user('user3', 'wrong') is False


def test_authenticate_user_nonexistent():
    """Проверяет вход для несуществующего пользователя."""
    assert registration.authenticate_user('no_user', '123') is False


def test_authenticate_user_empty_input():
    """Проверяет вход с пустыми данными."""
    assert registration.authenticate_user('', '') is False


def test_display_users_returns_list():
    """Проверяет, что функция возвращает список пользователей."""
    registration.add_user('user4', 'user4@mail.com', 'xyz')
    users = registration.display_users()
    assert isinstance(users, list)
    assert all(len(u) == 2 for u in users)
