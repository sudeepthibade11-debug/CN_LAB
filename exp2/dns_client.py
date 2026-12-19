
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

domain = input("Enter domain name: ")

client.sendto(domain.encode(), ("localhost", 12345))

data, address = client.recvfrom(1024)

print("IP Address:", data.decode())

client.close()
