import os
from typing import Any
def is_live() -> bool:
    return bool(os.getenv("NVIDIA_API_KEY"))

def ensure_dir(path: str) -> None:
    import os
    os.makedirs(path, exist_ok=True)
