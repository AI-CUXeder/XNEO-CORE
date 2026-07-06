def sieve_prompt(prompt: str) -> str:
    if prompt is None:
        return ""
    p = " ".join(str(prompt).split())
    return p
