# A stray local module: it shadows the standard library `json` for anything that
# runs from this directory.
def dumps(value):
    return str(value)
