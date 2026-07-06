# Dilithium wrapper (mock/fallback)
import os, hashlib
KEY_DIR = os.path.expanduser("~/.xneo_sign")
os.makedirs(KEY_DIR, exist_ok=True)
try:
    from oqs import Signature
    _OQS_AVAILABLE = True
except Exception:
    _OQS_AVAILABLE = False
try:
    from nacl.signing import SigningKey
    from nacl.encoding import HexEncoder
    _PYNACL_AVAILABLE = True
except Exception:
    _PYNACL_AVAILABLE = False

if _OQS_AVAILABLE:
    ALG = "Dilithium5"
    KEYPATH = os.path.join(KEY_DIR, f"oqs_{ALG}.key")
    def _load_or_create_oqs():
        if os.path.exists(KEYPATH):
            with open(KEYPATH, "rb") as f:
                sk_bytes = f.read()
            sig = Signature(ALG, private_key=sk_bytes)
            return sig
        sig = Signature(ALG)
        with open(KEYPATH, "wb") as f:
            f.write(sig.export_secret_key())
        try:
            os.chmod(KEYPATH, 0o600)
        except Exception:
            pass
        return sig
    _SIG = _load_or_create_oqs()
    def sign_message(msg: bytes) -> str:
        signed = _SIG.sign(msg)
        return signed.hex()
    def get_public_key() -> str:
        return _SIG.get_public_key().hex()
elif _PYNACL_AVAILABLE:
    KEYPATH = os.path.join(KEY_DIR, "ed25519.key")
    def _load_or_create_nacl():
        if os.path.exists(KEYPATH):
            with open(KEYPATH, "rb") as f:
                data = f.read()
            try:
                return SigningKey(data)
            except Exception:
                pass
        sk = SigningKey.generate()
        with open(KEYPATH, "wb") as f:
            f.write(sk.encode())
        try:
            os.chmod(KEYPATH, 0o600)
        except Exception:
            pass
        return sk
    _SK = _load_or_create_nacl()
    def sign_message(msg: bytes) -> str:
        sig = _SK.sign(msg).signature
        return sig.hex()
    def get_public_key() -> str:
        return _SK.verify_key.encode(encoder=HexEncoder).decode()
else:
    def sign_message(msg: bytes) -> str:
        return hashlib.sha256(msg).hexdigest()
    def get_public_key() -> str:
        return "NO_SIGNER_AVAILABLE"
