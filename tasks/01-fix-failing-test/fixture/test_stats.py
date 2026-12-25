from stats import pages


def test_exact_multiple():
    assert pages(10, 5) == 2


def test_remainder():
    assert pages(11, 5) == 3
