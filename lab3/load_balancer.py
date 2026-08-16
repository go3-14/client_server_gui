import socket
import threading

SERVERS = [5001, 5002, 5003]
rr_index = 0
active_connections = {5001: 0, 5002: 0, 5003: 0}

def get_rr_server():
    """Round Robin: Distributes sequentially and cyclically"""
    global rr_index
    server = SERVERS[rr_index]
    rr_index = (rr_index + 1) % len(SERVERS)
    return server

def get_lc_server():
    """Least Connection: Finds the server with the minimum active connections"""
    return min(active_connections, key=active_connections.get)

def handle_client(client_conn, algo):
    if algo == "RR":
        server_port = get_rr_server()
    else:
        server_port = get_lc_server()

    active_connections[server_port] += 1
    print(f"Routing to Port {server_port} | Current Connections: {active_connections}")

    server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_sock.connect(('localhost', server_port))
        
        data = client_conn.recv(1024)
        server_sock.sendall(data)
        
        response = server_sock.recv(1024)
        client_conn.sendall(response)
    finally:
        server_sock.close()
        client_conn.close()
        active_connections[server_port] -= 1

def start_lb(algo):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(('localhost', 5000))
    s.listen(10)
    print(f"Load Balancer running on port 5000 | Algorithm: {algo}")
    
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn, algo), daemon=True).start()

if __name__ == '__main__':
    print("1. Round Robin (RR)\n2. Least Connection (LC)")
    choice = input("Select Load Balancing Algorithm (RR/LC): ").strip().upper()
    if choice not in ["RR", "LC"]:
        print("Invalid choice, defaulting to RR")
        choice = "RR"
    start_lb(choice)