import socket
import struct
import paho.mqtt.client as mqtt
import ssl

# UDP config (Simulink listener)
UDP_IP = "127.0.0.1"
UDP_PORT = 5006

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# MQTT config
MQTT_BROKER = "localhost"
MQTT_PORT = 8883  # Match sender's secure port
MQTT_TOPIC = "text"  # Or change to "text" if testing with sender's publish
USERNAME = "admin"
PASSWORD = "StrongPassword123"
CA_CERT = "broker.crt"  # Same as sender

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to broker ✅ (TLS)")
        client.subscribe(MQTT_TOPIC)
    else:
        print(f"Failed to connect, rc={rc}")

def on_message(client, userdata, msg):
    try:
        freq = float(msg.payload.decode())
        print(f"Received frequency: {freq}")
        
        # Pack as 32-bit float (LittleEndian)
        data = struct.pack('<f', freq)
        sock.sendto(data, (UDP_IP, UDP_PORT))
        
    except Exception as e:
        print("Error:", e)

# MQTT Client Setup
client = mqtt.Client(client_id="py_receiver", clean_session=True)  # Match sender; no protocol specified (defaults to v3.1.1)
client.username_pw_set(USERNAME, PASSWORD)

# Enable TLS
client.tls_set(
    ca_certs=CA_CERT,
    certfile=None,
    keyfile=None,
    tls_version=ssl.PROTOCOL_TLSv1_2
)
client.tls_insecure_set(True)  # For self-signed cert

client.on_connect = on_connect
client.on_message = on_message

client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
print("Listening for MQTT messages...")
client.loop_forever()