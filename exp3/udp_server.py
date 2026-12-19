
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("localhost", 12346))

print("UDP Server is waiting for messages...")

while True:
    data, address = server.recvfrom(1024)

    message = data.decode()

    print("Client says:", message)

    reply = "Message received by server"

    server.sendto(reply.encode(), address)
