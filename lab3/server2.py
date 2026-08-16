import socket

HOST = '0.0.0.0'
PORT = 9010

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Stateless server listening on {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            with conn:
                print(f"[+] Connected: {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    try:
                        count_str, message = data.decode().split(":", 1)
                        count = int(count_str)
                        response = f"Message #{count} received: {message}"
                    except:
                        response = "Invalid format. Send as count:message"
                    
                    conn.sendall(response.encode())
                print(f"[-] Disconnected: {addr}")

if __name__ == "__main__":
    main()