import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("Server2 čeka vezu...")

conn, addr = server.accept()

with conn:
    print(f"Server1 se povezao: {addr}")
    conn.sendall("Server2 je spreman za replikaciju.".encode("utf-8"))

server.close()
print("Server2 je završio rad.")