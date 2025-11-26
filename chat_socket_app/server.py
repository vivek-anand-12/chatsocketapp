import socket
import threading

def handle_client(conn, addr):
    print(f"Connected by {addr}")
    try:
        while True:
            data = conn.recv(1024)
            if not data or data.decode('utf-8').strip() == 'quit':
                break
            message = data.decode('utf-8').strip()
            print(f"Client: {message}")
            response = input("Server response (or 'quit' to end): ")
            if response.lower() == 'quit':
                conn.sendall(b'quit')
                break
            conn.sendall(f"Server: {response}".encode('utf-8'))
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
        print("Connection closed.")

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('0.0.0.0', 12345))
server_socket.listen(5)
print("Chat server listening on port 12345...")

while True:
    conn, addr = server_socket.accept()
    client_thread = threading.Thread(target=handle_client, args=(conn, addr))
    client_thread.start()
