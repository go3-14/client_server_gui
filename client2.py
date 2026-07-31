import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

while True:

    message = input("You: ")
    client.send(message.encode())

    if message == "OK":
        break

    reply = client.recv(1024).decode()

    print("Server:", reply)

    if reply == "OK":
        break

client.close()