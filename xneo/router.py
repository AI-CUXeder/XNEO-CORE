def select_tier(prompt: str) -> str:
    if not prompt:
        return "small"
    l = len(prompt.split())
    if l < 30:
        return "small"
    if l < 200:
        return "medium"
    return "large"
