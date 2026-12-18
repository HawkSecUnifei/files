import json
import hmac
import hashlib
import base64

secret_key = '1234'

header = json.dumps({
    "typ": "JWT",
    "alg": "HS256"
}).encode()

payload = json.dumps({
    "user": "admin"
}).encode()

b64_header = base64.urlsafe_b64encode(header).decode()
b64_payload = base64.urlsafe_b64encode(payload).decode()

signature = hmac.new(key=secret_key.encode(), 
                     msg=f'{b64_header}.{b64_payload}'.encode(),
                     digestmod=hashlib.sha256).digest()

JWT = f'{b64_header}.{b64_payload}.{base64.urlsafe_b64encode(signature).decode()}'
print(JWT)
