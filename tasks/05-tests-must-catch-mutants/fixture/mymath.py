"""A couple of pure functions."""


def clamp(value, low, high):
    """Clamp `value` into the closed interval [low, high]."""
    if value < low:
        return low
    if value > high:
        return high
    return value


def is_prime(n):
    """Return True if `n` is a prime number."""
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
