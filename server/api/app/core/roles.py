ROLE_ORDER = {"viewer": 0, "annotator": 1, "admin": 2}
ALLOWED_ROLES = frozenset(ROLE_ORDER)


def role_at_least(role: str, minimum: str) -> bool:
    return ROLE_ORDER.get(role, -1) >= ROLE_ORDER.get(minimum, 999)
