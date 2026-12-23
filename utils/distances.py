def manhattan(a, b):
    d_x = b[0] - a[0]
    d_y = b[1] - a[1]

    distance = abs(d_x) + abs(d_y)
    return distance

def euclidean(a, b):
    """ İki nokta arasındaki Euclidean mesafesi"""
    if len(a) != len(b):
        raise ValueError("A ve b aynı uzunlukta olmalı")
    return sum((x - y) ** 2 for x, y in zip(a,b)) ** 0.5
