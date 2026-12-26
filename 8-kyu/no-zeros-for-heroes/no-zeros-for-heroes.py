def no_boring_zeros(n):
    if n == 0:
        return 0
    
    num = n
    while num % 10 == 0: # Condition to check if the number has trailing zero
        num = num // 10  # To remove one trailing zero at a time
    return num