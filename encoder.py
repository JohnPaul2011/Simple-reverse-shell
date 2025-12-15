import base64

ip = "127.0.0.1"
port = "4455"
key = b"X" *32

def encrpyt(data):
    return base64.b64encode(bytes(a ^ b for a, b in zip(data.encode(), (key * (len(data) // len(key) + 1))[:len(data)]))).decode()

print("ENCRYPTED_HOST_BASE64 = "+ encrpyt(ip))
print("ENCRYPTED_PORT_BASE64 = "+ encrpyt(port))

