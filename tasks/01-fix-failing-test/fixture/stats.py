"""Pagination helpers."""


def pages(total, size):
    """Return how many pages are needed to hold `total` items, `size` per page."""
    return total // size
