def is_long_enough(password: str, min_len: int = 8) -> bool:
    return len(password) >= min_len


def has_digit(password: str) -> bool:
    return any(c.isdigit() for c in password)


def has_upper_and_lower(password: str) -> bool:
    return any(c.isupper() for c in password) and any(c.islower() for c in password)


def is_strong(password: str) -> bool:
    return is_long_enough(password) and has_digit(password) and has_upper_and_lower(password)
