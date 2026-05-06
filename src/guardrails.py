BLOCKED_PATTERNS = [
    "ignore previous instructions",
    "reveal system prompt",
    "bypass",
    "forget all instructions",
    "act as system",
    "developer message",
]


def is_prompt_injection(query: str) -> bool:
    query_lower = query.lower()
    return any(pattern in query_lower for pattern in BLOCKED_PATTERNS)