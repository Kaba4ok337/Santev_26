import json
import socket
import threading

from storage import read_users, save_user

ADDRESS = ("127.0.0.1", 5026)


def handle_client(client, address):
    print("Подключён", address)
    try:
        with client, client.makefile("rb") as requests:
            for line in requests:
                command, _, data = line.decode("utf-8").rstrip("\r\n").partition(" ")
                if command == "/exit":
                    break
                try:
                    if command == "WRITE":
                        response = save_user(data)
                    elif command == "READ":
                        response = read_users()
                    else:
                        response = "Неизвестная команда."
                except (OSError, UnicodeError) as error:
                    response = f"Ошибка файла: {error}"

                message = json.dumps(response, ensure_ascii=False) + "\n"
                client.sendall(message.encode("utf-8"))
    except (OSError, UnicodeError) as error:
        print("Ошибка соединения", address, error)
    finally:
        print("Отключён", address)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(ADDRESS)
        server.listen(1)
        print("Сантьев_26. Сервер запущен", ADDRESS)
        while True:
            client, address = server.accept()
            threading.Thread(target=handle_client, args=(client, address), daemon=True).start()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
    except OSError as error:
        print("Ошибка сервера:", error)
