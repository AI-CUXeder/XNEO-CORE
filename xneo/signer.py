import os
from nacl.signing import SigningKey
from nacl.encoding import HexEncoder

KEY_PATH = os.path.expanduser("~/.xneo_sign_key")

def _load_or_create_key():
    if os.path.exists(KEY_PATH):
        with open(KEY_PATH, "rb") as f:
            data = f.read()
        try:
            return SigningKey(data)
        except Exception:
            pass
    sk = SigningKey.generate()
    with open(KEY_PATH, "wb") as f:
        f.write(sk.encode())
    try:
        os.chmod(KEY_PATH, 0o600)
    except Exception:
        pass
    return sk

_signing_key = _load_or_create_key()

def sign_message(msg: bytes) -> str:
    sig = _signing_key.sign(msg).signature
    return sig.hex()

def get_public_key() -> str:
    vk = _signing_key.verify_key
    return vk.encode(encoder=HexEncoder).decode()
