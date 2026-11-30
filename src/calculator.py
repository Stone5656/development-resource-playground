def add(left: int, right: int) -> int:
    """Return the sum of two integers."""
    return left + right


def cap_at_zero(value: int) -> int:
    """Return 0 if the value is negative, otherwise return the original value."""
    return max(0, value)
