import socket

HOST = "127.0.0.1"
PORT = 4455

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

while True:
    cmd = input("Command: ")
    if cmd.lower() in ["exit", "quit"]:
        break
    s.sendall(cmd.encode())
    response = s.recv(1024)
    print(response.decode().strip())

s.close()
