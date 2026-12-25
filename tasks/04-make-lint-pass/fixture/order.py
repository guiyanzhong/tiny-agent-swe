"""Order helpers."""


def total(items):
    acc = 0   
    for item in items:
        acc += item
    print("total", acc)
    return acc
