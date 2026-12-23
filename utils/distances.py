def minkowski(a, b, p):
    if len(a) != len(b):
        raise ValueError("a ve b aynı uzunlukta olmalı")
    return sum(abs(x - y) ** p for x, y in zip(a, b)) ** (1 / p)

def manhattan(a, b):
    """
    d_x = b[0] - a[0]
    d_y = b[1] - a[1]

    distance = abs(d_x) + abs(d_y)
    return distance
    """
    return minkowski(a, b , 1)

def euclidean(a, b):
    """
    if len(a) != len(b):
        raise ValueError("A ve b aynı uzunlukta olmalı")
    return sum((x - y) ** 2 for x, y in zip(a,b)) ** 0.5
    """
    return minkowski(a, b, 2)
