import os
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIVATE_KEY_PATH = os.path.join(BASE_DIR, 'private_key.pem')
PUBLIC_KEY_PATH = os.path.join(BASE_DIR, 'public_key.pem')

def get_jwt_keys():
    if not os.path.exists(PRIVATE_KEY_PATH) or not os.path.exists(PUBLIC_KEY_PATH):
        private_key = ec.generate_private_key(ec.SECP521R1())
        public_key = private_key.public_key()

        with open(PRIVATE_KEY_PATH, 'wb') as f:
            f.write(private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            ))

        with open(PUBLIC_KEY_PATH, 'wb') as f:
            f.write(public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            ))

    with open(PRIVATE_KEY_PATH, 'r') as f:
        private_pem = f.read()
        
    with open(PUBLIC_KEY_PATH, 'r') as f:
        public_pem = f.read()

    return private_pem, public_pem