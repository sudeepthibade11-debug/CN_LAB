
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = input("Enter a message: ")

client.sendto(message.encode(), ("localhost", 12346))

data, address = client.recvfrom(1024)

print("Server says:", data.decode())

client.close()
