def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def add(a, b):
    return [x+y for x, y in zip(a, b)]

def sub(a, b):
    return [x-y for x, y in zip(a, b)]

def scale(v, s):
    return [x*s for x in v]
