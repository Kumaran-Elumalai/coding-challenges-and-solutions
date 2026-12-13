def is_triangle(a, b, c):
    # Using Triangle inequality Theorem
    # Sum of any two sides must be strictly greater
    return ((a+b>c) and (b+c>a) and (c+a>b))
​