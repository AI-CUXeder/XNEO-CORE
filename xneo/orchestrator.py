from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any
from .sieve import sieve_prompt
from .router import select_tier
from .model_router import generate_response
from .cache import cache_get, cache_set, cache_info
from .signer import sign_message, get_public_key
from .healer import heal_response
from .utils import is_live
import hashlib

app = FastAPI(title="XNEO-CORE (demo)")

class InferRequest(BaseModel):
    prompt: str
    top_k: int = 1

class InferResponse(BaseModel):
    response: str
    tier: str
    signature: str
    public_key: str
    meta: Dict[str, Any]

def __meta_hash(prompt: str, resp: str) -> str:
    return hashlib.sha256((prompt + "|" + resp).encode()).hexdigest()

@app.post("/infer", response_model=InferResponse)
def infer(req: InferRequest):
    raw = req.prompt
    try:
        prompt = sieve_prompt(raw)
        cached = cache_get(prompt)
        if cached:
            resp = cached
            tier = "cache"
        else:
            tier = select_tier(prompt)
            resp = generate_response(prompt, tier, top_k=req.top_k)
            cache_set(prompt, resp)
        meta = {"ml_dsa_87": __meta_hash(prompt, resp), "cache_info": cache_info()}
        signature = sign_message(resp.encode())
        pub = get_public_key()
        return {"response": resp, "tier": tier, "signature": signature, "public_key": pub, "meta": meta}
    except Exception as e:
        fallback = heal_response(e, raw)
        signature = sign_message(fallback.encode())
        pub = get_public_key()
        return {"response": fallback, "tier": "healed", "signature": signature, "public_key": pub, "meta": {"error": str(e)}}

@app.get("/health")
def health():
    return {"status": "ok", "live_mode": is_live()}
