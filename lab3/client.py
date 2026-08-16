import socket
import threading

def send_request(client_id):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(('localhost', 5000)) 
        
        s.sendall(f"Request from Client #{client_id}".encode())
        response = s.recv(1024).decode()
        
        print(f"[Client {client_id}] Received: {response}")
        s.close()
    except Exception as e:
        print(f"[Client {client_id}] Failed to connect: {e}")

if __name__ == '__main__':
    print("Starting multithreaded client simulation...")
    threads = []
    
    for i in range(1, 7):
        t = threading.Thread(target=send_request, args=(i,))
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()
        
    print("All client requests finished.")