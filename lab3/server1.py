import socket
import threading

HOST = '0.0.0.0'
PORT = 9009

client_message_count = {}

def handle_client(conn, addr):
    print(f"[+] Connected: {addr}")
    client_message_count[addr] = 0
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            client_message_count[addr] += 1
            response = f"Message #{client_message_count[addr]} received: {data.decode()}"
            conn.sendall(response.encode())
    finally:
        conn.close()
        del client_message_count[addr]
        print(f"[-] Disconnected: {addr}")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Stateful server listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    main()