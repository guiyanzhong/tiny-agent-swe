def clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return low
    return value


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
