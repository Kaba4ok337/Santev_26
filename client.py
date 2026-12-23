import json
import socket

ADDRESS = ("127.0.0.1", 5026)


def main():
    with socket.create_connection(ADDRESS) as client, client.makefile("rb") as replies:
        while True:
            print("\n1. Записать данные\n2. Прочитать данные\n0. Выход")
            choice = input("Ваш выбор: ").strip()
            if choice in ("0", "/exit"):
                client.sendall(b"/exit\n")
                return
            if choice == "1":
                data = input("ID:Фамилия:Имя:Отчество:Возраст → ")
                command = "WRITE " + data
            elif choice == "2":
                command = "READ"
            else:
                print("Введите 1, 2 или 0.")
                continue

            client.sendall((command + "\n").encode("utf-8"))
            reply = replies.readline()
            if not reply:
                print("Сервер закрыл соединение.")
                return
            print(json.loads(reply))


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nВыход.")
    except OSError as error:
        print("Проверьте подключение к серверу:", error)
