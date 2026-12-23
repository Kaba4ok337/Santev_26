from pathlib import Path
from threading import Lock

DATA_FILE = Path(__file__).parent / "data" / "users.txt"
file_lock = Lock()


def save_user(data):
    fields = data.split(":")

    if len(fields) != 5:
        return "Ошибка формата данных."

    user_id, surname, name, patronymic, age = fields

    if not user_id.isdigit() or not age.isdigit():
        return "ID и возраст должны быть числами."

    if not surname.isalpha() or not name.isalpha() or not patronymic.isalpha():
        return "ФИО должно состоять из букв."

    with file_lock:
        DATA_FILE.parent.mkdir(exist_ok=True)

        with DATA_FILE.open("a", encoding="utf-8") as file:
            file.write(f"{user_id} {surname} {name} {patronymic}, {age}\n")

    return "Данные записаны."


def read_users():
    with file_lock:
        if not DATA_FILE.exists():
            return "Нет записей."

        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = file.read()

        if not data:
            return "Нет записей."

        return data