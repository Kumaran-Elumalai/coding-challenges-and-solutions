def is_square(n):
    if n < 0:
        return False
​
    #result = False
​
    for i in range(n + 1):
        if i * i >= n:
            return i*i==n
    
    return False
            