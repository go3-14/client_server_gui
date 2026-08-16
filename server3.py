import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000


def handle_client(client, address):
    print(f"{address} connected")

    try:
        client.recv(1024)

        current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

        client.send(current_time.encode())

    except Exception as e:
        print(e)

    client.close()
    print(f"{address} disconnected")


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print(f"Day-Time Server running on {HOST}:{PORT}")

while True:
    client, address = server.accept()

    threading.Thread(
        target=handle_client,
        args=(client, address),
        daemon=True
    ).start()