from .calc import old_total


def report(items):
    return {"count": len(items), "total": old_total(items)}
