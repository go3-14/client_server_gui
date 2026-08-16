import socket
import time

def test_stateful_server():
    """Client logic for Server 1 (Port 9009)"""
    print("--- Testing Stateful Server ---")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(('127.0.0.1', 9009))
            
            messages = ["Hello", "Is anyone there?", "Goodbye"]
            
            for msg in messages:
                print(f"Sending: {msg}")
                s.sendall(msg.encode())
                response = s.recv(1024).decode()
                print(f"Received: {response}\n")
                time.sleep(1)
                
    except ConnectionRefusedError:
        print("Error: Stateful server is not running on port 9009.")

def test_stateless_server():
    """Client logic for Server 2 (Port 9010)"""
    print("--- Testing Stateless Server ---")
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect(('127.0.0.1', 9010))
            
            messages = ["Hello", "Is anyone there?", "Goodbye"]
            client_state_count = 1 
            
            for msg in messages:
                formatted_msg = f"{client_state_count}:{msg}"
                
                print(f"Sending: {formatted_msg}")
                s.sendall(formatted_msg.encode())
                response = s.recv(1024).decode()
                print(f"Received: {response}\n")
                
                client_state_count += 1
                time.sleep(1)
                
    except ConnectionRefusedError:
        print("Error: Stateless server is not running on port 9010.")

if __name__ == "__main__":
    test_stateful_server()
    print("-" * 30 + "\n")
    test_stateless_server()