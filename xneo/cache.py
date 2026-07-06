import hashlib, time
_cache = {}
_TTL = 60 * 60
def _key(prompt: str) -> str:
    return hashlib.sha256(prompt.encode()).hexdigest()
def cache_get(prompt: str):
    k = _key(prompt)
    entry = _cache.get(k)
    if not entry:
        return None
    value, ts = entry
    if ts + _TTL < time.time():
        del _cache[k]
        return None
    return value
def cache_set(prompt: str, response: str):
    k = _key(prompt)
    _cache[k] = (response, time.time())
def cache_info():
    return {"size": len(_cache)}
