import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print("Server Started")

while True:

    client, address = server.accept()

    print(f"{address} Connected")

    while True:

        message = client.recv(1024).decode()

        if not message:
            break

        print("Client:", message)

        if message == "OK":
            break

        reply = input("Server: ")

        client.send(reply.encode())

        if reply == "OK":
            break

    client.close()

    print("Waiting for another client...")