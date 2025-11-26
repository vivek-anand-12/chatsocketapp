import socket
import sys

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect(('localhost', 12345))
    print("Connected to chat server!")
    while True:
        message = input("Client message (or 'quit' to end): ")
        if message.lower() == 'quit':
            client_socket.sendall(b'quit')
            break
        client_socket.sendall(message.encode('utf-8'))
        data = client_socket.recv(1024)
        if not data or data.decode('utf-8').strip() == 'quit':
            break
        print(data.decode('utf-8').strip())
except Exception as e:
    print(f"Client error: {e}")
finally:
    client_socket.close()
    print("Client disconnected.")
