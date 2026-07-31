import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))

server.listen()

print("Server Started")


def handle_client(client, address):

    print(address, "connected")

    while True:

        try:

            message = client.recv(1024).decode()

            if not message:
                break

            print(f"{address}: {message}")

            if message == "OK":
                break

        except:
            break

    client.close()

    print(address, "disconnected")


while True:

    client, address = server.accept()

    thread = threading.Thread(target=handle_client,
                              args=(client, address))

    thread.start()