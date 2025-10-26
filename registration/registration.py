import sqlite3

DB_NAME = 'users.db'


def create_db():
    """Создаёт базу данных и таблицу пользователей, если она отсутствует."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                email TEXT NOT NULL,
                password TEXT NOT NULL
            )
        ''')
        conn.commit()


def add_user(username, email, password):
    """Добавляет пользователя в базу данных. Возвращает True при успехе, False при конфликте."""
    if not username or not email or not password:
        return False
    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                (username, email, password)
            )
            conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False


def authenticate_user(username, password):
    """Проверяет, существует ли пользователь с заданным логином и паролем."""
    if not username or not password:
        return False
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            'SELECT 1 FROM users WHERE username=? AND password=?',
            (username, password)
        )
        return cursor.fetchone() is not None


def display_users():
    """Возвращает список пользователей (логин и email) для отображения."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT username, email FROM users')
        return cursor.fetchall()


def user_choice():
    """Возвращает выбор пользователя."""
    print("\n1. Авторизоваться")
    print("2. Зарегистрироваться")
    return input("Введите ваш выбор (1/2): ")


def main():
    """Основная логика программы."""
    create_db()
    print("Существующие пользователи:")
    for username, email in display_users():
        print(f"Логин: {username}, Email: {email}")

    choice = user_choice()
    if choice == '1':
        username = input("Введите логин: ")
        password = input("Введите пароль: ")
        if authenticate_user(username, password):
            print("Авторизация успешна.")
        else:
            print("Неверный логин или пароль.")
    elif choice == '2':
        username = input("Введите логин нового пользователя: ")
        email = input("Введите адрес электронной почты нового пользователя: ")
        password = input("Введите пароль нового пользователя: ")
        if add_user(username, email, password):
            print("Регистрация успешна.")
        else:
            print("Ошибка: пользователь с таким логином уже существует или данные некорректны.")
    else:
        print("Неверный ввод. Пожалуйста, введите 1 или 2.")


if __name__ == "__main__":
    main()
