import socket
import threading
import time

def handle_client(conn, addr, port):
    data = conn.recv(1024).decode()
    print(f"[Server on Port {port}] Received: {data}")
    
    time.sleep(1) 
    
    conn.sendall(f"Successfully processed by server on port {port}".encode())
    conn.close()

def start_server(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('localhost', port))
    s.listen(5)
    print(f"Backend Server started on port {port}")
    
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn, addr, port), daemon=True).start()

if __name__ == '__main__':
    for p in [5001, 5002, 5003]:
        threading.Thread(target=start_server, args=(p,), daemon=True).start()
    
    print("All servers running. Press Ctrl+C to stop.")
    while True:
        time.sleep(1)