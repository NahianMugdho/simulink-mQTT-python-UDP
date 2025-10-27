import socket
import struct

# UDP listener settings
UDP_IP = "127.0.0.1"  # localhost
UDP_PORT = 5005       # same port as Simulink UDP Send

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

print(f"Listening on {UDP_IP}:{UDP_PORT} ...")

while True:
    data, addr = sock.recvfrom(1024)  # buffer size
    if len(data) >= 4:
        # Convert first 4 bytes to float
        value = struct.unpack('>f', data[:4])[0]  # use '<f' for LittleEndian, '>f' for BigEndian
        print(f"Received: {value}")
