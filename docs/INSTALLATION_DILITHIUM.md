# INSTALLATION - Dilithium (liboqs / pyoqs)

This document describes how to install liboqs and the Python bindings (pyoqs/oqs) on Ubuntu 22.04+.

WARNING: Building and installing liboqs requires native tooling (cmake, build-essential) and may install system libraries. Follow your organization's security policy for native builds.

## Ubuntu (recommended)

1. Install system prerequisites

```bash
sudo apt update
sudo apt install -y git build-essential cmake pkg-config python3-dev python3-venv libssl-dev libgmp-dev
```

2. Clone and build liboqs

```bash
git clone --depth 1 https://github.com/open-quantum-safe/liboqs.git
cd liboqs
mkdir build && cd build
cmake -GNinja ..
cmake --build . --target install
# Optionally run tests (may be slow)
# ctest --output-on-failure
```

3. Install Python bindings (pyoqs) into your virtualenv

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pyoqs
# or if packaging name is 'oqs' in your environment:
# pip install oqs
```

4. Verify import

```python
python - <<PY
try:
    import oqs
    print('oqs/pyoqs import OK')
except Exception as e:
    print('oqs import failed:', e)
PY
```

Notes
- Some distributions may provide liboqs packages – prefer distro packages when available.
- If you prefer not to build liboqs locally, use the ED25519 fallback present in xneo/signer_dilithium.py (it will be used automatically if pyoqs/oqs is not found).
- For production, use a hardened build and store secret keys in KMS (do NOT commit private keys to the repository).

## macOS

macOS users may try brew install liboqs (if formula exists) or follow liboqs build instructions. See upstream: https://github.com/open-quantum-safe/liboqs

## Example usage

```python
from xneo import signer_dilithium as signer
msg = b"hello"
sig = signer.sign_message(msg)
print('signature (hex):', sig[:64])
print('public_key:', signer.get_public_key()[:64])
```
