
import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server.bind(("localhost", 12345))

print("DNS Server is running...")

dns_records = {
    "google.com": "142.250.183.14",
    "youtube.com": "142.250.190.46",
    "facebook.com": "157.240.241.35"
}

while True:
    data, address = server.recvfrom(1024)

    domain = data.decode()

    print("Received request:", domain)

    ip = dns_records.get(domain, "Domain not found")

    server.sendto(ip.encode(), address)
